# 07 · Watch — Lecture 7: TCP Congestion Control

- **Slides:** https://stevetarzia.com/teaching/340/slides/CS-340%20Lecture%2007%20-%20TCP%20Congestion%20Control.pdf
- **Video:** YouTube playlist video 7

## Key concepts
- cwnd evolution: slow start → CA → fast retransmit/recovery
- Reaction to 3 dup-ACKs vs. timeout
- Fairness of AIMD under shared bottleneck
- Throughput ≈ MSS / (RTT · √loss)

## Notes
-

## Self-check
- [ ] I can draw the cwnd curve through slow start, CA, fast retransmit, timeout.
- [ ] I can explain why MD on timeout uses ssthresh = cwnd/2.
- [ ] I can argue why AIMD converges to fairness.
