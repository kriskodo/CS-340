from dataclasses import dataclass


@dataclass
class Request:
    method: str
    path: str
    # continue here
