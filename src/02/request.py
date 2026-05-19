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
