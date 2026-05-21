import socket
from pathlib import Path

from lib.request import Request
from lib.response import Response

HOST, PORT = "localhost", 8080
BASE = Path(__file__).resolve().parent


def resolve_target(path: str) -> tuple[int, str, bytes, str]:
    """Return (status, reason, body)."""
    filename = path.lstrip("/") or "index.html"
    file_at_path = (BASE / filename).resolve()

    if not file_at_path.is_relative_to(BASE):
        return 404, "Not Found", b"<h1>404</h1>", "text/html"

    if file_at_path.suffix not in (".htm", ".html"):
        return 403, "Forbidden", b"<h1>403</h1>", "text/html"

    if not file_at_path.is_file():
        return 404, "Not Found", b"<h1>404</h1>", "text/html"

    return 200, "OK", file_at_path.read_bytes(), "text/html"


def handle_connection(conn: socket.socket):
    """supports only GET only for now"""
    buffer = bytearray()
    while b"\r\n\r\n" not in buffer:
        chunk = conn.recv(4096)
        if not chunk:
            return
        buffer.extend(chunk)
    request = Request.from_bytes(bytes(buffer))

    status, reason, body, content_type = resolve_target(request.path)

    response = Response(
        status=status,
        reason=reason,
        headers={
            "Content-Type": content_type,  # static for now text/html this is got from the file type what is resolved
            "Content-Length": str(len(body)),
            "Connection": "close",
        },
        version="HTTP/1.1",
        body=body,
    )

    conn.sendall(response.to_bytes())


def main():
    with socket.create_server((HOST, PORT)) as server:
        server.listen(5)
        print(f"Listening on http://{HOST}:{PORT}/")
        while True:
            conn, addr = server.accept()
            with conn:
                handle_connection(conn)


if __name__ == "__main__":
    main()
