"""Shared by acli-rest-get.py and acli-rest-write.py: identity from acli, the env file, one HTTP helper.
Stdlib only. Nothing here decides what may be sent; each script does that."""
import base64
import gzip
import http.client
import json
import pathlib
import re
import subprocess
import time
import zlib
import urllib.error
import urllib.parse
import urllib.request

HOST_RE = re.compile(r"^[a-z0-9-]+\.atlassian\.net$")
UUID_RE = re.compile(r"^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$")
API_HOST = "api.atlassian.com"
TIMEOUT = 30
ENV_FILE = pathlib.Path.home() / ".claude" / "atlassian.env"
ALLOWED_METHODS = ("GET", "POST", "PUT", "DELETE")
GET_TRIES = 4  # a filtering proxy can cut a large body mid-read; GET only, a write is never resent
USER_AGENT = f"Python-urllib/{urllib.request.__version__}"  # what urllib sent before the keep-alive opener
RETRY_DELAY = 1  # seconds, times the attempt number
# transport failures: dropped or cut connection (IncompleteRead is an HTTPException, not an OSError), cut gzip
_NET_ERRORS = (urllib.error.URLError, http.client.HTTPException, OSError, EOFError, zlib.error)


class Fatal(Exception):
    """Stop with a FATAL line. Nothing was sent unless the caller says so."""


class HttpError(Fatal):
    """The server answered with a non-2xx status. The request was sent."""

    def __init__(self, code, netloc, detail):
        super().__init__(f"HTTP {code} from {netloc}: {detail}")
        self.code = code


class NetError(Fatal):
    """No usable answer: timeout, refused or dropped connection. Whether the server acted is unknown."""


class _Response:
    """The body of one response; reading it, or leaving the with block, closes the connection."""

    def __init__(self, conn, resp):
        self._conn, self._resp = conn, resp

    def read(self, *_):
        try:
            return self._resp.read()
        finally:
            self._conn.close()

    def close(self):
        self._conn.close()

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.close()


class KeepAliveOpener:
    """urllib-shaped opener on http.client that never sends `Connection: close`: the macOS sandbox proxy cuts a
    body when the upstream closes after it (anthropics/claude-code#99650). A 3xx is an HTTPError, never followed."""

    def __init__(self, proxies=None):
        self.proxies = urllib.request.getproxies_environment() if proxies is None else proxies

    def connection(self, url, timeout):
        """(connection, request target, extra headers) for url: through the env proxy unless NO_PROXY covers it."""
        u = urllib.parse.urlsplit(url)
        cls = http.client.HTTPSConnection if u.scheme == "https" else http.client.HTTPConnection
        path = urllib.parse.urlunsplit(("", "", u.path or "/", u.query, ""))
        proxy = self.proxies.get(u.scheme)
        if not proxy or urllib.request.proxy_bypass_environment(u.hostname, self.proxies):
            return cls(u.hostname, u.port, timeout=timeout), path, {}
        # shortcut: the proxy itself is spoken to in plain HTTP, as urllib does; an https:// proxy URL is not TLS'd
        p = urllib.parse.urlsplit(proxy if "://" in proxy else "http://" + proxy)
        auth = {}
        if p.username is not None:
            raw = f"{urllib.parse.unquote(p.username)}:{urllib.parse.unquote(p.password or '')}"
            auth = {"Proxy-Authorization": "Basic " + base64.b64encode(raw.encode()).decode()}
        if u.scheme == "https":
            conn = cls(p.hostname, p.port or 80, timeout=timeout)
            conn.set_tunnel(u.hostname, u.port or 443, headers=auth)
            return conn, path, {}
        return http.client.HTTPConnection(p.hostname, p.port or 80, timeout=timeout), url, auth

    def open(self, req, timeout=None):
        conn, target, extra = self.connection(req.full_url, timeout)
        try:
            conn.request(req.get_method(), target, body=req.data,
                         headers={"User-Agent": USER_AGENT, **dict(req.header_items()), **extra})
            resp = conn.getresponse()
        except BaseException:
            conn.close()
            raise
        out = _Response(conn, resp)
        if resp.status >= 300:
            raise urllib.error.HTTPError(req.full_url, resp.status, resp.reason, resp.headers, out)
        return out


def default_opener():
    return KeepAliveOpener()


def run_command(cmd, spawn=subprocess.run):
    try:
        return spawn(cmd, capture_output=True, text=True)
    except FileNotFoundError:
        raise Fatal(f"`{cmd[0]}` not found on PATH") from None


def parse_json(text, source):
    try:
        return json.loads(text)
    except ValueError:
        raise Fatal(f"response from {source} is not JSON") from None


def acli_identity(run):
    r = run(["acli", "jira", "auth", "status"])
    if r.returncode != 0:
        raise Fatal("acli jira auth status failed; run `acli jira auth login` first")
    sites = re.findall(r"^\s*Site:\s*(\S+)\s*$", r.stdout, re.M)
    emails = re.findall(r"^\s*Email:\s*(\S+)\s*$", r.stdout, re.M)
    if len(sites) != 1 or len(emails) != 1:
        raise Fatal("acli jira auth status: expected exactly one Site and one Email")
    host = re.sub(r"^https?://", "", sites[0]).rstrip("/")
    if not HOST_RE.match(host):
        raise Fatal(f"site {host!r} is not a *.atlassian.net host")
    if "@" not in emails[0]:
        raise Fatal("acli jira auth status: Email is not an email address")
    return host, emails[0]


def http_request(opener, method, url, auth=None, body=None, content_type="application/json", headers=None):
    """Send one request and return the body text. auth=(email, token) only ever goes to api.atlassian.com.
    HttpError when the server answers non-2xx; NetError when there is no answer."""
    if method not in ALLOWED_METHODS:
        raise Fatal(f"method {method!r} is not allowed")
    netloc = urllib.parse.urlsplit(url).netloc
    headers_out = {"Accept": "application/json", "Accept-Encoding": "gzip"}
    if auth is not None:
        if netloc != API_HOST:
            raise Fatal(f"refusing to send the credential to {netloc}")
        raw = f"{auth[0]}:{auth[1]}".encode()
        headers_out["Authorization"] = "Basic " + base64.b64encode(raw).decode()
    for k, v in (headers or {}).items():  # extra headers (Confluence XSRF opt-out); never the credential
        headers_out[k] = v
    if body is not None:
        headers_out["Content-Type"] = content_type
    req = urllib.request.Request(url, data=body, headers=headers_out, method=method)
    tries = GET_TRIES if method == "GET" else 1
    for attempt in range(1, tries + 1):
        try:
            with opener.open(req, timeout=TIMEOUT) as resp:
                return _unzip(resp.read()).decode()
        except urllib.error.HTTPError as e:  # a status is an answer: never retried
            try:
                detail = _unzip(e.read()).decode(errors="replace")[:500]
            except _NET_ERRORS:  # the error body itself was cut: the status is still the answer
                detail = "(body unreadable)"
            raise HttpError(e.code, netloc, detail) from None
        except _NET_ERRORS as e:
            if attempt == tries:
                raise NetError(f"request to {netloc} failed: {type(e).__name__}") from None
            time.sleep(RETRY_DELAY * attempt)


def _unzip(raw):
    """Decode a gzip body (sniffed by magic bytes: JSON or text never starts with them)."""
    return gzip.decompress(raw) if raw[:2] == b"\x1f\x8b" else raw


def http_get(opener, url, auth=None):
    return http_request(opener, "GET", url, auth)


def cloud_id(host, opener):
    info = parse_json(http_get(opener, f"https://{host}/_edge/tenant_info"), host)
    cid = info.get("cloudId", "") if isinstance(info, dict) else ""
    if not isinstance(cid, str) or not UUID_RE.match(cid):
        raise Fatal("cloudId lookup did not return a UUID")
    return cid


ENV_ALIASES = {
    "ACLI_SITE": ("ACLI_REST_READ_SITE", "ACLI_REST_WRITE_SITE"),
    "ACLI_EMAIL": ("ACLI_REST_READ_EMAIL", "ACLI_REST_WRITE_EMAIL"),
    "ACLI_JIRA_TOKEN": ("ACLI_REST_READ_TOKEN", "ACLI_REST_WRITE_JIRA_TOKEN"),
    "ACLI_CONFLUENCE_TOKEN": ("ACLI_REST_WRITE_CONFLUENCE_TOKEN", "ACLI_REST_WRITE_CONFLUENCE_V1_TOKEN",
                              "ACLI_REST_WRITE_CONFLUENCE_FILE_TOKEN"),
}


def read_env_file(env_file):
    """Return {KEY: value} from a KEY=value file. Refuses a file readable by group or others."""
    try:
        if env_file.stat().st_mode & 0o077:
            raise Fatal(f"{env_file} is readable by group or others; run: chmod 600 {env_file}")
        text = env_file.read_text()
    except FileNotFoundError:
        raise Fatal(f"token file {env_file} not found (see the script docstring)") from None
    pairs = re.findall(r"^\s*(?:export\s+)?([A-Z_][A-Z0-9_]*)=(.*?)\s*$", text, re.M)
    values = {k: v[1:-1] if len(v) > 1 and v[0] == v[-1] and v[0] in "\"'" else v for k, v in pairs}
    for product_key, keys in ENV_ALIASES.items():  # one key per product or identity part; a per-operation key still wins
        for key in keys:
            if product_key in values:
                values.setdefault(key, values[product_key])
    return values
