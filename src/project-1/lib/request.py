from dataclasses import dataclass, field


@dataclass
class Request:
    path: str
    method: str
    version: str = "HTTP/1.1"
    headers: dict[str, str] = field(default_factory=dict)
    body: bytes = b""

    def to_bytes(self) -> bytes:
        lines = [f"{self.method} {self.path} {self.version}"]
        lines += [f"{k}: {v}" for k, v in self.headers.items()]
        head = "\r\n".join(lines) + "\r\n\r\n"
        return head.encode() + self.body

    @classmethod
    def from_bytes(cls, raw: bytes) -> "Request":
        head_bytes, body = raw.split(b"\r\n\r\n", 1)
        head = head_bytes.decode("utf-8", errors="replace")

        parts = head.split("\r\n")  # split into lines first

        request_line = parts[0]

        method, path, version = request_line.split(" ", 2)
        headers = {}

        header_lines = parts[1:]

        for line in header_lines:
            if not line:
                continue
            key, value = line.split(": ", 1)
            headers[key.lower()] = value

        return cls(path, method, version, headers, body)
