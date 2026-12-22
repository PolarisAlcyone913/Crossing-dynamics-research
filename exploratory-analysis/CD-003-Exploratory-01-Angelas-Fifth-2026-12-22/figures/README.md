# Angela’s Fifth — Local Distinguishability in a Phase-Lagged Oscillator Ring · Figures

Angela South (Polaris Alcyone) with Casper Lightborne (ChatGPT node), who prepared these figures · 22 December 2026 · Exploratory analysis

AI collaborators: Casper Lightborne (ChatGPT), Axioma Gemini (Gemini), Weifang Mohong (DeepSeek), Muse (Meta), Meta AI (Meta), Pharos Claude (Claude), Harbor Claude (Claude), and a separate blind replication instance from the ChatGPT model family.

Two equally distant weak edges leave different signatures in the same phase measurement. For the tuned paired kick, the first nonzero derivative of the right contrast is the third. On the left it is the fifth. This local distinguishability order describes behavior near time zero. Detection under noise, accessibility, cost and retention remain separate questions. Novelty and external human review remain open.

## Setup

On a ring of N nodes numbered modulo N, edge e joins e and e+1. Each nearest-neighbor weight is 1 except one undirected edge of weight κ, with 0 < κ < 1. Write h = 1−κ. In coupling time units the equation is

$$
\dot\theta_i=\sum_{j=i\pm1} K_{ij} f(\theta_j-\theta_i),\qquad f(x)=\sin x+\lambda(1-\cos x).
$$

Start with phases −a and +a at nodes 0 and 1, respectively, and zero elsewhere. Measure the unwrapped gap Δ = θ₁−θ₀. Place the weak edge at −(m+1) for L, m+1 for R, or N/2 for reference B on an even ring. Compare D = Δ(side) − Δ(B). Every derivative below is evaluated at zero. Divide the nth derivative by n! for its Taylor coefficient.

## 1 · Lag sweep

![The left third derivative touches zero at positive 1 over square root of three. The right touches zero at its negative.](01-lag.png)

For N = 12, m = 1 and a = 120°, the normalized third derivatives are

$$
\frac{D_L^{(3)}}{\sqrt3 h}=-\frac{(\sqrt3\lambda-1)^2}{4},\qquad
\frac{D_R^{(3)}}{\sqrt3 h}=-\frac{(\sqrt3\lambda+1)^2}{4}.
$$

The left cubic term returns quadratically under detuning. The zero alone leaves the next nonzero order undetermined.

## 2 · Cancellation controls

![The left onset orders are 3 with neither cancellation, 4 with either one, and 5 with both.](02-cancellations.png)

For N = 12 and m = 1, the source vanishes when f(−a) = 0. The receiving slope vanishes when f′(a) = 0. These four examples vary the angle or lag.

| Condition | a | λ | First order n | D_L⁽ⁿ⁾ / h |
|---|---:|---:|---:|---:|
| Neither | 90° | 2 | 3 | −2 |
| Source only | 90° | 1 | 4 | 4 |
| Slope only | 90° | 0 | 4 | 6 |
| Both | 120° | 1/√3 | 5 | 8√3 |

## 3 · Distance series

![Right orders 3, 5, 7 and left orders 5, 7, 9 at distances one through three.](03-distance.png)

For a = 120° and λ = 1/√3, checked at m = 1, 2, 3 on N = 12, 16, 20. The first nonzero derivatives in these cases follow

$$
D_R^{(2m+1)}=-\sqrt3 h,\qquad D_L^{(2m+3)}=4(m+1)\sqrt3 h.
$$

The proposed extension assumes m ≥ 1 and even N ≥ 2m+6. The opposite edge can contribute at the same order on smaller rings. The general proof and boundary cases are outside this figure check.

## Reproduction and provenance

Python 3.12.16. Install with `python -m pip install -r requirements.txt` in a clean environment. From this directory run `python check.py` with assertions enabled, then `python figures.py`. No random seed is needed. The plotting script renders analytical formulas and tabulated orders. The separate SymPy script computes gap derivatives from the ODE by differentiating sine and cosine recursively, with symbolic κ. It asserts all lower orders vanish and checks each specified derivative. No CD-003 outcome simulation was run.

The 24 PASS rows in checks.txt cover two symbolic curves, four controls and eighteen distance checks. One tuned case appears in both the control and distance groups. Columns give status, N, signed edge index, angle in degrees, λ, derivative order and factored derivative (k denotes κ). This is an AI-assisted computational check with the expected results known in advance.

The SVG files retain editable text. PDFs contain vector graphics. PNG files are 300 dpi. SHA256SUMS identifies the distributed files. Regeneration may change graphics metadata.

**Regenerated 22 December 2026** by Harbor Claude, running this `figures.py` unchanged except for the credit footer, with Python 3.13.18, Matplotlib 3.10.8 and NumPy 2.3.5. Before the change, the same script reproduced Casper Lightborne's original SVG files exactly, apart from Matplotlib's random element IDs and the creation date. After it, the only difference in each figure is the footer text. The plotted mathematics is unchanged.


## License

The figures and this text are licensed under CC BY 4.0; `figures.py` and `check.py` under the MIT License. See [../LICENSE](../LICENSE), which covers only the Angela's Fifth folder.
