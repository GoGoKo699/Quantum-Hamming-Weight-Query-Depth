# Learn the project

The problem is to recover an unknown bit string's **integer Hamming weight** from a single simultaneous layer of calls to its bit oracle. The scientific distinction is between the number of oracle ports and the number of sequential oracle rounds, not the number of gates in an entire circuit.

Start with the [Watrous bridge](WATROUS_BRIDGE.md), which supplies the quantum-information foundations and a complete two-address example. Then follow the [30-milestone understanding map](MILESTONES.md). Its 12 background/preliminaries milestones connect phase kickback, the Fourier basis, ensembles and spin sectors; its 18 narrative/innovation milestones connect these objects to the one-layer bound, the separation from sequential counting and the effect of losing query ports.

For the [two-port loss result](../science/two-port-loss.md), follow M12–M13 and M27–M30. A lost address can belong either to the mask or to a pair of padding calls. That ambiguity explains how the survivors can still reveal its input bit.

Use the [triple example](WATROUS_BRIDGE.md#why-randomize-the-order) to explain why copying a checksum into the order without hiding it can spoil the probe. Follow the [port-order construction](../science/port-order.md) to see how to remove the protected registers.

For [arbitrary loss counts](../science/loss-law.md), start with the [five-address example](WATROUS_BRIDGE.md#counting-without-the-lost-addresses). In M27–M30 follow the difference between a fixed number of losses, many losses and very few survivors. The same decoder can work on hidden branches even when no register stores their identities.

The selected educational anchor is **John Watrous, *The Theory of Quantum Information* (Cambridge University Press, 2018)**. The bridge identifies the author's January 2018 manuscript and relevant sections. No knowledge of the entire book is needed. The actual query-model choices, angular-momentum estimates and new converse are developed in the project's [scientific model](../science/model.md), [converse](../science/converse.md), [critical window](../science/critical-window.md) and [parallel upper bound](../science/parallel-upper.md), not claimed as textbook results.
