import sys

from client.client import CurlClient


def main(raw_url: str):
    client = CurlClient()

    response = client.run(raw_url)
    ctype = response.headers.get("content-type", "")
    if not ctype.startswith("text/html"):
        print(f"Non-HTML content-type: {ctype}", file=sys.stderr)
        sys.exit(1)

    sys.stdout.write(
        response.body.decode("utf-8", errors="replace")
    )  # print adds \n and body already has it..

    if response.status >= 400:
        sys.exit(1)
    sys.exit(0)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python -m client.http_client <url>", file=sys.stderr)
        sys.exit(1)
    main(sys.argv[1])
