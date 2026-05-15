# 10 · Watch — Lecture 10: Router Internals & Routing Algorithms

- **Slides:** https://stevetarzia.com/teaching/340/slides/CS-340%20Lecture%2010%20-%20Router%20Internals%20and%20Routing%20Algorithms.pdf
- **Video:** YouTube playlist video 10

## Key concepts
- Forwarding (data plane) vs. routing (control plane)
- LS: each node floods, every node has full topology, runs Dijkstra locally
- DV: each node only knows neighbors; iterative exchange
- LS converges faster; DV uses less message overhead but can loop

## Notes
-

## Self-check
- [ ] I can run Dijkstra by hand on a 5-node graph.
- [ ] I can run Bellman-Ford by hand and show count-to-infinity.
- [ ] Checkpoint: hand-run both algorithms; explain how NAT breaks end-to-end.
