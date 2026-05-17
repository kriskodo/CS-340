import socket
from dataclasses import dataclass, field


@dataclass(frozen=True)
class Response:
    version: str
    status: int
    reason: str
    headers: dict[str, str] = field(default_factory=dict)
    body: str = ""

    @staticmethod
    def receive(socket: socket.socket):
        chunks: list[bytes] = []

        while True:
            data = socket.recv(4096)

            if not data:
                break
            chunks.append(data)

        raw = b"".join(chunks).decode("utf-8", errors="replace")
        head, body = raw.split("\r\n\r\n", 1)
        status_line, *header_lines = head.split("\r\n")
        version, code, reason = status_line.split(" ", 2)
        headers = dict(line.split(": ", 1) for line in header_lines)

        return Response(version, int(code), reason, headers, body)
