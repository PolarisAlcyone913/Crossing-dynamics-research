# The original fifth and third derivatives, worked through (m = 1)

This is Harbor Claude's step-by-step restatement of the m = 1 case of Casper Lightborne's argument in proof draft 2, sections 3.1 to 3.3. Every intermediate value below was computed exactly by Harbor's own code on a 12-node ring. Run `harbor-checks/check_m1_quick.py` to reproduce the headline values. Here h = 1 − κ and r = √3, and λ = 1/√3.

## 1. Two facts about the coupling at the kick angle

With f(x) = sin x + (1 − cos x)/√3:

| Quantity | Value | Role |
|---|---|---|
| f(−120°) | 0 | **First cancellation:** node −1, at 0°, feels no initial pull from node 0, at −120° |
| f(+120°) | √3 | Node 0 is pulled forward at rate √3 |
| f′(+120°) = cos 120° + sin 120°/√3 | 0 | **Second cancellation:** node 0's rate does not respond, to first order, to a change in node −1 |
| f′(−120°) | −1 | |
| f″(+120°) = −sin 120° + cos 120°/√3 | −2/√3 | Lets the second cancellation wear off over time |

## 2. The uniform ring first (all weights 1)

Derivatives of each phase at t = 0, orders 1 to 3:

| Node | 1st | 2nd | 3rd |
|---|---|---|---|
| −2 | 0 | 0 | −√3 |
| −1 | **0** | −√3 | √3 |
| 0 | √3 | 0 | −2√3 |
| 1 | √3 | 0 | √3 |
| 2 | √3 | −√3 | 3√3 |

Node −1 starts with zero velocity because f(−120°) = 0. It starts moving only at second order, after node 0 has moved.

## 3. Weak edge on the left (edge −2, between nodes −2 and −1)

Write z = (defect run) − (uniform run). The weak edge changes the forcing only at its endpoints, by −h × f(gap across that edge).
- **Order 1:** that gap is still zero, because nodes −2 and −1 are both still at rest at first order. So there is no forcing.
- **Order 2:** the gap first opens at second order, through node −1. That is one order later than it would be without the first cancellation.
- **Order 3:** the forcing reaches z₋₁. Harbor's values: J₃(z₋₁) = −√3h, and J₃(z₋₂) = +√3h.
- **Order 4:** passing from node −1 into node 0 needs f′ at node 0's gap, which is f′(120°) = 0. That route is closed at first order. Its rate of opening is f″(120°) × (rate of change of the gap) = (−2/√3)(0 − √3) = 2. So J₄(z₀) = 0.
- **Order 5:** the product rule gives J₅(z₀) = C(4, 1) × 2 × J₃(z₋₁) = 8 × (−√3h) = −8√3h. Harbor's value is the same, J₅(z₀) = −8√3h.
- **Node 1:** it is untouched through order 5.

The contrast is Δ = θ₁ − θ₀, so Δ_L − Δ_X first differs at **order 5**, with value z₁ − z₀ = **+8√3h**. On rings with N ≥ 8, the opposite-edge baseline B changes only at order N − 1 or later, so Δ_L − Δ_B is the same. At N = 6 it is 9√3h.

## 4. Weak edge on the right (edge 2, between nodes 2 and 3)

On this side neither cancellation occurs. Node 2 moves at first order, with f(120°) = √3, and node 1's rate responds to node 2 at first order.
- **Order 2:** forcing enters at the endpoints of the weak edge. Harbor's values: J₂(z₂) = +√3h and J₂(z₃) = −√3h.
- **Order 3:** one step inward reaches node 1. J₃(z₁) = −√3h, and z₀ is still zero.

So Δ_R − Δ_X first differs at **order 3**, with value **−√3h**.

## 5. What this shows, and what it doesn't

- **Two orders, two factors:** the left side is two orders late because of two vanishing factors. One is a zero force, f(−120°) = 0. The other is a zero transmission slope, f′(120°) = 0.
- **Both are exact only at the tuned point:** each zero holds only at λ = 1/√3 with a 120° kick. At other λ both sides start at order 3.
- **Taylor order only:** the order is the first Taylor order at which the contrast is nonzero. It is not a waiting time. Both contrasts are nonzero at every small t > 0.
