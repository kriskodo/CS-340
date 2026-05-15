# Project 3 — Routing Lab

- **Spec:** https://stevetarzia.com/teaching/340/projects/project-3.html
- **Test cases:** https://stevetarzia.com/teaching/340/projects/project%203%20test%20cases/
- **Starts:** Week 5 (after Lecture 10)
- **Due:** end of Week 7
- **Language:** Python 3 (event-driven simulator)

## What you'll build
1. **Distance-vector router** — Bellman-Ford; advertise/receive vectors from neighbors; converge a routing table.
2. **Link-state router** — controlled flooding of link-state advertisements; run Dijkstra locally to build the table.
3. Both routers must react to link weight changes and node failures and re-converge.

## Topics it cements
- Distance-vector and link-state algorithms in code (not just on paper)
- Event-driven simulation
- Routing table data structures, longest-prefix match
- Convergence behavior, count-to-infinity, oscillation

## Checklist
- [ ] Distance-vector implementation passes all test cases
- [ ] Link-state implementation passes all test cases
- [ ] Handles link weight changes
- [ ] Handles node up/down events
