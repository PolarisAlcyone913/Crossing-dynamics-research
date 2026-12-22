# Prior art and open questions

**Prior-art assessment is underway.** No novelty is claimed. Casper Lightborne's focused search did not find this exact pair of cancellations, the distance formula and the baseline correction together. That search is not documented here (search terms, sources and dates). Priority remains open.

## References listed in proof draft 2

| Reference | Relevance as stated by Casper | Checked by Harbor |
|---|---|---|
| M. C. Cross, Improving the Frequency Precision of Oscillators by Synchronization, Phys. Rev. E 85, 046214 (2012), [arXiv:1109.3684](https://arxiv.org/abs/1109.3684), Eq. (5) | Same coupling law, γ renamed λ | **Yes.** Eq. (5) is Γ(φ) = sin φ + γ(1 − cos φ) between nearest neighbours. Cross's model adds frequency disorder and noise. |
| Gill and Li, Identifying Network Structure of Nonlinear Dynamical Systems, [arXiv:2509.13505](https://arxiv.org/abs/2509.13505), Eqs. (33)–(35) | Edge-weight perturbations under partial observation, sinusoidal Kuramoto | Exists (arXiv abstract read). **Description differs:** the paper identifies network structure (topologies) for contraction and Kuramoto systems; Casper describes edge-weight perturbations. Equations (33) to (35) not checked. |
| Riascos, Dissimilarity between synchronization processes on networks, [arXiv:2309.13163](https://arxiv.org/abs/2309.13163), Fig. 4 | Transient comparison of a ring and a ring with an added edge | Exists (arXiv abstract read). A hypertorus-based metric comparing synchronization processes. Fig. 4 not checked. |
| Pohjanpalo, System identifiability based on the power series expansion of the solution, [link](https://www.sciencedirect.com/science/article/pii/0025556478900639) | Power-series method | Exists: Mathematical Biosciences 41, 21–33 (1978). |
| Structural Properties of Dynamic Systems Biology Models: Identifiability, Reachability, and Initial Conditions, [link](https://www.mdpi.com/2227-9717/5/2/29) | Lie derivatives, rank tests, special initial states | Exists: Villaverde and Banga, Processes 5(2), 29 (2017). |
| Liu, Slotine and Barabási, Observability of complex systems, [link](https://pmc.ncbi.nlm.nih.gov/articles/PMC3574950/) | Graphical sensor selection | Exists: PNAS 110(7), 2460–2465 (2013). |
| Whalen et al., Observability and Controllability of Nonlinear Networks: The Role of Symmetry, [doi](https://doi.org/10.1103/PhysRevX.5.011005) | Symmetry and sensor choice | Exists (title and DOI found by search; arXiv:1307.5478). Page not read. |
| Schaub et al., Graph partitions and cluster synchronization in networks of oscillators, [doi](https://doi.org/10.1063/1.4961065), Sec. III.B.3 | Synchronous and transverse perturbations | Exists (arXiv:1608.04283, published September 2016). Section III.B.3 not checked. |
| Rahimian and Preciado, Failure Detection and Isolation in Integrator Networks, [arXiv:1409.5401](https://arxiv.org/abs/1409.5401) | Shortest-path conditions for fault detection | Exists (arXiv abstract read). Assumptions 1 and 2 not checked. |
| Zhang, Witthaut and Timme, Topological Determinants of Perturbation Spreading in Networks, [doi](https://doi.org/10.1103/PhysRevLett.125.218301) | Topology and timing of transient responses | Exists: Phys. Rev. Lett. 125, 218301 (2020), found by search. Page not read. |

Harbor checked that each reference exists and, where noted, read its abstract. Except for Cross, nobody has checked whether the cited passages say what Casper's descriptions claim. Links are as Casper listed them.

## Open questions

1. **A complete proof:** a formal order-counting lemma, a stated inductive hypothesis and competing-path bounds for all m and N.
2. **Prior art:** a documented search, especially in Taylor-series identifiability, relative degree of network outputs, and fault isolation in nonlinear networks.
3. **Finite-time distinguishability:** whether the order delay survives as a measurable delay under explicit sampling, noise and a decision rule. See [CD-003A](../../proposals/CD-003A-Finite-Time-Distinguishability/).
4. **Consequences:** whether the local difference predicts any change in transitions, return cost or retention. See [CD-003B](../../proposals/CD-003B-Consequential-Accessibility/).
5. **Robustness:** heterogeneous frequencies, multiple weak edges, added links, and parameters near the tuned point.
6. **Rank and relative degree:** whether the result says anything about state observability rank or control relative degree. It has not been shown to.
7. **External human review:** outstanding.
