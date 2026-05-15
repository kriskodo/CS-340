# Project 2 — Reliable Streaming Transport (Simplified TCP over UDP)

- **Spec:** https://stevetarzia.com/teaching/340/projects/project-2.html
- **Starts:** Week 3 (after Lecture 5/6)
- **Due:** end of Week 5
- **Language:** Python 3 (UDP sockets, threading)

## What you'll build (incrementally)
1. **Chunking & reassembly** — split a stream into UDP packets with sequence numbers; receiver reorders.
2. **Reliable delivery** — ACKs, timeouts, retransmission; corruption detection via MD5.
3. **Pipelining** — Go-Back-N or Selective Repeat with a sender window and background ACK listener.
4. **Connection teardown** — FIN handshake; clean shutdown.
5. **Performance** — delayed ACKs, piggyback ACKs.

## Topics it cements
- UDP sockets
- The actual mechanics behind everything in K&R §3.4
- Multi-threading, locks, thread pools
- Why TCP is *hard*

## Checklist
- [ ] Stop-and-wait reliable transfer
- [ ] Corruption detection via MD5 hash
- [ ] Pipelined GBN or SR sender
- [ ] Thread-safe background ACK listener
- [ ] FIN handshake
- [ ] Performance optimizations and benchmarking
