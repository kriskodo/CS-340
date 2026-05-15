# Project 1 — HTTP Client & Web Server

- **Spec:** https://stevetarzia.com/teaching/340/projects/project-1.html
- **Starts:** Week 2 (after Lecture 3)
- **Due:** end of Week 3
- **Language:** Python 3 (BSD sockets, no external libraries)

## What you'll build (incrementally)
1. **`curl`-like client** — open a TCP socket, send a raw HTTP/1.1 GET, parse the response.
2. **Single-connection web server** — accept one connection, serve static `.html` from disk with proper headers (Content-Length, Content-Type, status codes 200/301/302/403/404).
3. **Multi-connection web server** — use `select` for multiplexed I/O across many clients without threads.
4. **Dynamic JSON endpoint** — parse query parameters and return a JSON multiplication result.

## Topics it cements
- Sockets API (`socket`, `bind`, `listen`, `accept`, `recv`, `send`)
- Raw HTTP message format and parsing
- Non-blocking I/O with `select`
- HTTP status code semantics, MIME types, redirects

## Checklist
- [ ] Part 1: HTTP client
- [ ] Part 2: single-connection server
- [ ] Part 3: `select`-based multi-connection server
- [ ] Part 4: JSON API endpoint
- [ ] Test against real browsers and `curl -v`
