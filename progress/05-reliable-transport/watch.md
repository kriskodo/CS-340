# 05 · Watch — Lecture 5: Reliable Transport

- **Slides:** https://stevetarzia.com/teaching/340/slides/CS-340%20Lecture%2005%20-%20Reliable%20Transport.pdf
- **Video:** YouTube playlist video 5

## Key concepts
- Why reliability is hard over a lossy channel
- Stop-and-wait FSM (rdt 3.0)
- Pipelining: GBN vs. SR (cumulative vs. selective ACKs)
- Window sizing relative to seq-num space
- Utilization formulas

## Notes
-

## Self-check
- [ ] I can sketch the rdt 3.0 sender FSM from memory.
- [ ] I can explain why SR needs `window ≤ seq_space/2`.
- [ ] I can compute utilization of stop-and-wait vs. GBN given RTT and bandwidth.
