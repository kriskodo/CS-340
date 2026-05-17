import socket
import sys
from urllib.parse import urlparse

from response import Response

url = urlparse(sys.argv[1])
address = (url.hostname, 80)

with socket.create_connection(address) as socket:
    socket.send(f"GET / HTTP/1.0\r\nHost: {url.hostname}\r\n\r\n".encode())
    response = Response.receive(socket)
    print(response)
