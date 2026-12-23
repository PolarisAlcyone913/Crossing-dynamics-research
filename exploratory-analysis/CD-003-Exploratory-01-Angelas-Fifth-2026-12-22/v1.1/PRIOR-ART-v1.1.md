# Prior art and citations (v1.1)

**No novelty is claimed.** Several AI-assisted searches (Casper Lightborne, Pharos Claude, Harbor Claude, with Axioma Gemini and Weifang Mohong) were run on 22–23 December 2026. They overlap heavily and all searched the same open web, so they are not independent. None searched MathSciNet, zbMATH, Web of Science or Google Scholar. "Not found" is not "new".

## Summary
- **The tools are established.** The coupling, the distance-based ordering of derivatives, and the idea that a vanishing coefficient raises the first differing order are all known.
- **Not found in the searches:** the side-dependent pair of orders 2m + 3 and 2m + 1 at matched distance caused by phase lag; the joint tuning at which both the source term f(−a) and the return slope f′(a) vanish; the coefficients 4(m + 1)√3(1 − κ) and −√3(1 − κ); the finite-ring corrections (4m + 5, 8m + 6); and the exceptional-angle values.
- **The most defensible description:** an exact, worked nonlinear example in a known area.
- **A useful reading of the tuned point.** With λ = tan α, f(x) = [sin(x − α) + sin α]/cos α (the Sakaguchi form). The kick a sits at the maximum of f (a = π/2 + α), and −a is f's nontrivial zero (−a = 2α − π). Together these give α = π/6, a = 2π/3, λ = 1/√3.

## Closest known results

| Topic | Reference | How it relates |
|---|---|---|
| The coupling law | H. Blasius and R. Tönjes, Phys. Rev. Lett. 95, 084101 (2005), Eq. (2) | Γ(φ) = sin φ + γ(1 − cos φ), nearest neighbours. The earliest source found. |
| | R. Tönjes and B. Blasius, Phys. Rev. E 80, 026202 (2009), Eqs. (3)–(4) | The same law on weighted networks |
| | M. C. Cross, Phys. Rev. E 85, 046214 (2012), Eq. (5); arXiv:1109.3684 | The same law; notes that the (1 − cos) term breaks odd symmetry |
| | J. C. Bronski, T. E. Carty and L. DeVille, arXiv:1803.07962 | The compensated Sakaguchi form, equal to this law up to scale |
| Round-trip order 2m + 1 | S. Pozza and F. Tudisco, SIAM J. Matrix Anal. Appl., doi:10.1137/17M1133920; arXiv:1709.05132, Lemma 5.1 | Polynomial entries are unchanged up to the round-trip distance after an edge change. This gives the right-side count in the linear, nonnegative setting. It doesn't say whether the next coefficient is nonzero. |
| Derivative-jump fault location | M. A. Rahimian and V. M. Preciado: ACC 2015, pp. 677–682 (arXiv:1409.5401); IEEE Trans. Control Netw. Syst. 2(2), 183–192 (2015) (arXiv:1408.3164); arXiv:1308.1968 | First jump at order distance + 1. The jump carries the state difference across the failed link, which is zero in every placement here, so their rule gives nothing in this setting. |
| Relative degree and distance | B. Briegel, D. Zelazo, M. Bürger and F. Allgöwer, 50th IEEE CDC-ECC (2011) | Relative degree equals distance + 1 in consensus networks |
| Short-time spreading | X. Zhang and M. Timme, Eur. J. Appl. Math. 34(3), 429–466 (2023) (arXiv:2403.05746); X. Zhang, D. Witthaut and M. Timme, Phys. Rev. Lett. 125, 218301 (2020) | Leading orders set by distance, with products of weights along shortest paths |
| Cancellation raising the order | Z. Szigeti, G. Homa, Z. Zimborás and B. Barankai, Phys. Rev. A 100, 062320 (2019) | In quantum walks, interference can raise the short-time exponent. A different system and mechanism. |
| Symmetry hides a change (§5.1) | A. J. Whalen, S. N. Brennan, T. D. Sauer and S. J. Schiff, Phys. Rev. X 5, 011005 (2015); arXiv:2610.33304 (Fattore and Valcher); arXiv:2006.14269 (Aguiar and Dias) | Symmetry reduces observability; from symmetric starts, topology changes can be invisible |
| Terminology | K. R. Godfrey and M. J. Chapman, Math. Comput. Simul. 32(3), 273–295 (1990) | "Indistinguishability" is an established term in identifiability. "Local distinguishability" here means the first differing derivative order between two prescribed models. |
| Power-series identifiability | H. Pohjanpalo, Math. Biosci. 41, 21–33 (1978) | The power-series method |

Adjacent recent preprints, read only in part: F. P. Maiale, arXiv:2611.41024 (local and paired kicks in Sakaguchi rings, long-time response; Casper reports that its Proposition G.2 needs positive slopes and doesn't cover this case, which Harbor hasn't checked); L. Liu, arXiv:2612.22114 (noise and nonreciprocity in phase-lagged oscillators; read by Casper only, no matching derivation reported).

## Corrections to the v1.0 list
- **Rahimian and Preciado.** v1.0 described them as giving shortest-path conditions for fault detection. That is right, but their rule needs the two endpoints of the changed edge to start in different states. Here both start at zero, so the round-trip count is closer to Pozza and Tudisco's lemma. arXiv:1409.5401 is the ACC 2015 paper. Only arXiv:1408.3164 is the 2015 TCNS paper.
- **Gill and Li (arXiv:2509.13505)** identify network structure using contraction theory, not edge-weight changes or time derivatives. Not close.
- **Coupling priority.** Blasius and Tönjes (2005) precede Cross (2012). Cite both.
- **Wolter et al. (Chaos 28, 063122, 2018)** were cited in a council search for "a disturbance d hops away appears as t^d". The paper doesn't state this. Cite Zhang and Timme instead.
- **arXiv:2403.05797** is by Zhang, Witthaut and Timme (the arXiv copy of the 2020 PRL), not Zhang and Timme.
- **Aguiar and Dias** were cited as 2021. Only the 2020 arXiv version (2006.14269) was found.
- **Whalen et al. and Zhang, Witthaut and Timme**, listed in v1.0 as found by search only, have now been read and confirmed.

## Open
Human expert review for novelty, especially in nonlinear relative degree at singular points and in Taylor-series identifiability. Searches of MathSciNet, zbMATH and Google Scholar.
