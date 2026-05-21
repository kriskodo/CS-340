import socket
import sys
from dataclasses import dataclass
from urllib.parse import urlparse

from lib.request import Request
from lib.response import Response


@dataclass
class CurlClient:
    method: str = "GET"

    def run(self, raw_url: str):
        for _ in range(10):
            resp = self.fetch_once(raw_url)
            if resp.status in (301, 302):
                raw_url = resp.headers["location"]
                print(f"Redirected to: {raw_url}", file=sys.stderr)
                continue
            return resp
        print(f"Too many redirects: {raw_url}", file=sys.stderr)
        sys.exit(1)

    def fetch_once(self, raw_url: str):
        if not raw_url.startswith("http://"):
            print("only http:// calls are supported.", file=sys.stderr)
            sys.exit(1)

        url = urlparse(raw_url)

        if not url.hostname:
            print("Malformed input url.", file=sys.stderr)
            sys.exit(1)

        address = (url.hostname, url.port or 80)

        with socket.create_connection(address) as sock:
            req = Request(
                path=url.path or "/",
                method=self.method,
                headers={"Host": url.hostname, "Connection": "close"},
            )
            sock.sendall(req.to_bytes())

            chunks: list[bytes] = []

            while True:
                data = sock.recv(4096)

                if not data:
                    break
                chunks.append(data)

            raw = b"".join(chunks)

            return Response.from_bytes(raw)
