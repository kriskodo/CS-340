import socket
from dataclasses import dataclass, field


@dataclass(frozen=True)
class Response:
    status: int
    reason: str
    version: str = "HTTP/1.1"
    headers: dict[str, str] = field(default_factory=dict)
    body: bytes = b""

    def to_bytes(self) -> bytes:
        status_line = f"{self.version} {self.status} {self.reason}"
        lines = [status_line]
        lines += [f"{k}: {v}" for k, v in self.headers.items()]
        head = "\r\n".join(lines) + "\r\n\r\n"
        return head.encode("utf-8") + self.body

    @classmethod
    def from_bytes(cls, raw: bytes) -> "Response":
        head_bytes, body = raw.split(b"\r\n\r\n", 1)
        head = head_bytes.decode("utf-8", errors="replace")
        parts = head.split("\r\n")
        status_line = parts[0]
        version, status, reason = status_line.split(" ", 2)

        header_lines = parts[1:]
        headers = {}
        for line in header_lines:
            key, value = line.split(": ", 1)
            headers[key.lower()] = value
        return cls(int(status), reason, version, headers, body)

    @classmethod
    def receive(cls, socket: socket.socket):
        chunks: list[bytes] = []

        while True:
            data = socket.recv(4096)

            if not data:
                break
            chunks.append(data)

        raw = b"".join(chunks)

        return Response.from_bytes(raw)
