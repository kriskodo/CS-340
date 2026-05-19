import socket
from dataclasses import dataclass, field


@dataclass(frozen=True)
class Response:
    version: str
    status: int
    reason: str
    headers: dict[str, str] = field(default_factory=dict)
    body: bytes = b""

    @staticmethod
    def receive(socket: socket.socket):
        chunks: list[bytes] = []

        while True:
            data = socket.recv(4096)

            if not data:
                break
            chunks.append(data)

        raw = b"".join(chunks)
        head_bytes, body = raw.split(b"\r\n\r\n", 1)
        head = head_bytes.decode("utf-8", errors="replace")
        parts = head.split("\r\n")
        status_line = parts[0]
        version, code, reason = status_line.split(" ", 2)

        header_lines = parts[1:]
        headers = {}
        for line in header_lines:
            key, value = line.split(": ", 1)
            headers[key.lower()] = value

        return Response(version, int(code), reason, headers, body)
