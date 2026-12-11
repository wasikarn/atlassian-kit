#!/usr/bin/env python3
"""Self-check for acli_rest_common.http_request against a local HTTP server (127.0.0.1 only, no Atlassian).
Covers a filtering proxy that cuts large bodies: GET asks for gzip, decodes it, and retries a dropped
connection; a write is never retried. No framework — run directly: python3 test_acli_rest_common.py"""
import gzip
import http.server
import json
import sys
import threading
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import acli_rest_common as c  # noqa: E402

c.RETRY_DELAY = 0
BIG = json.dumps({"fields": {"description": "x" * 40000}})  # over the ~15 KB the proxy cut


def serve(plan):
    """plan: list of actions, one per request: 'truncate', 'drop', 'gzip', 'plain', 'gzip-500'."""
    seen = []

    class H(http.server.BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def handle_one_request(self):
            self.raw_requestline = self.rfile.readline(65537)
            if not self.raw_requestline or not self.parse_request():
                return
            n = int(self.headers.get("Content-Length") or 0)
            if n:
                self.rfile.read(n)
            seen.append((self.command, self.headers.get("Accept-Encoding")))
            action = plan[min(len(seen), len(plan)) - 1]
            self.close_connection = True
            if action == "drop":
                return  # close with no status line: RemoteDisconnected
            body = BIG.encode()
            code = 500 if action == "gzip-500" else 200
            if action in ("gzip", "gzip-500"):
                body = gzip.compress(b'{"errorMessages":["boom"]}' if code == 500 else body)
            self.send_response(code)
            if action in ("gzip", "gzip-500"):
                self.send_header("Content-Encoding", "gzip")
            if action == "truncate":
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body[:15000])  # then close: IncompleteRead
                return
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

    srv = http.server.HTTPServer(("127.0.0.1", 0), H)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, f"http://127.0.0.1:{srv.server_address[1]}/rest", seen


def opener():
    # no proxy: the sandbox's proxy env vars must not route 127.0.0.1 away
    return urllib.request.build_opener(c._NoRedirect, urllib.request.ProxyHandler({}))


def test_get_asks_for_gzip_and_decodes_it():
    srv, url, seen = serve(["gzip"])
    try:
        assert c.http_request(opener(), "GET", url) == BIG
        assert seen == [("GET", "gzip")], seen
    finally:
        srv.shutdown()


def test_get_retries_a_truncated_body_then_succeeds():
    srv, url, seen = serve(["truncate", "drop", "plain"])
    try:
        assert c.http_request(opener(), "GET", url) == BIG
        assert len(seen) == 3, seen
    finally:
        srv.shutdown()


def test_get_gives_up_after_four_tries_with_neterror():
    srv, url, seen = serve(["truncate"])
    try:
        try:
            c.http_request(opener(), "GET", url)
            raise AssertionError("expected NetError")
        except c.NetError as e:
            assert "IncompleteRead" in str(e), e
        assert len(seen) == c.GET_TRIES == 4, seen
    finally:
        srv.shutdown()


def test_write_is_never_retried():
    for method in ("POST", "PUT", "DELETE"):
        srv, url, seen = serve(["drop", "plain"])
        try:
            try:
                c.http_request(opener(), method, url, body=b"{}")
                raise AssertionError("expected NetError")
            except c.NetError:
                pass
            assert len(seen) == 1, (method, seen)
        finally:
            srv.shutdown()


def test_http_status_is_not_retried_and_gzip_error_body_is_readable():
    srv, url, seen = serve(["gzip-500"])
    try:
        try:
            c.http_request(opener(), "GET", url)
            raise AssertionError("expected HttpError")
        except c.HttpError as e:
            assert e.code == 500 and "boom" in str(e), e
        assert len(seen) == 1, seen
    finally:
        srv.shutdown()


if __name__ == "__main__":
    tests = [(n, f) for n, f in sorted(globals().items()) if n.startswith("test_")]
    failed = 0
    for n, f in tests:
        try:
            f()
            print(f"ok   {n}")
        except Exception as e:  # noqa: BLE001
            failed += 1
            print(f"FAIL {n}: {type(e).__name__}: {e}")
    print(f"{len(tests) - failed}/{len(tests)} passed")
    sys.exit(1 if failed else 0)
