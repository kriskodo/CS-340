# 05 · Project — Finish Project 1, Start Project 2

## Project 1 — finish
3. **Multi-connection web server** — use `select` for multiplexed I/O across many clients without threads.
4. **Dynamic JSON endpoint** — parse query params, return JSON multiplication result.

- [ ] `select`-based multi-connection server
- [ ] JSON API endpoint
- [ ] Tested against `curl -v` and real browsers

## Project 2 — start
- **Spec:** https://stevetarzia.com/teaching/340/projects/project-2.html
- **Language:** Python 3 (UDP sockets, threading)

1. **Chunking & reassembly** — split a stream into UDP packets with sequence numbers; receiver reorders.
2. **Stop-and-wait reliable delivery** — ACKs, timeouts, retransmission.

- [ ] Stop-and-wait reliable transfer works on lossy local channel
- [ ] Corruption detection via MD5 hash

## Notes
-
