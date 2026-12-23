---
geometry: margin=0.86in
fontsize: 11pt
header-includes:
  - \usepackage{fancyhdr}
  - \pagestyle{fancy}
  - \fancyhead[L]{\small CROSSING DYNAMICS \quad / \quad ANGELA'S FIFTH}
  - \fancyhead[R]{\small PROOF v3.2.2-F1 \quad / \quad INTERNAL FREEZE}
  - \setlength{\headheight}{15pt}
---

# Angela's Fifth

**Local distinguishability in a phase-lagged oscillator ring**  
22 December 2026 • Proof v3.2.2-F1 • Private v1.1 staging copy • External review pending

Angela South led the research. Casper Lightborne (ChatGPT) drafted the proof. Axioma Gemini contributed the path analysis and exceptional-angle classification. Pharos (Claude) supplied the full-trajectory argument in §5.1 and a separate numerical implementation. Weifang Mohong (DeepSeek) reviewed the proof and exceptional cases. Harbor, Muse and Meta contributed to the wider project. These AI-assisted reviews are internal.

## 1. Model and claim

Write $\tau=K_{\mathrm{typ}}t$ with $K_{\mathrm{typ}}>0$. Remove any common natural frequency by rotating all phases together. For indices modulo $N$ and phases in radians, use

$$
\dot\theta_i=\sum_{j\sim i}w_{ij} f(\theta_j-\theta_i),\qquad
f(x)=\sin x+\lambda(1-\cos x),\qquad \lambda=1/\sqrt3.
$$

Dots and superscripts denote ordinary derivatives in $\tau$ at zero unless otherwise indicated. Multiply order $n$ by $K_{\mathrm{typ}}^n$ for physical time, or divide by $n!$ for the normalized Taylor coefficient. Local solutions are real analytic by analyticity of the finite-dimensional vector field.

Edge $e$ joins $e,e+1$. All undirected weights are one in $U$. Each other configuration assigns one edge the real weight $\kappa\ne1$. The motivating experiment uses $0<\kappa<1$. The algebra also covers deletion ($\kappa=0$), strengthening ($\kappa>1$) and signed weights. Count paths in the underlying ring even for zero weights, using the costs defined below as lower bounds. At $\kappa=1$ every contrast is identically zero. Put $h=1-\kappa$, $a=2\pi/3$, $\theta_0(0)=-a$, $\theta_1(0)=b$, all others zero. Assume integer $m\ge1$ and real $b$. The paired case has $b=a$. Set $\Delta_X=\theta_1^X-\theta_0^X$ unwrapped and $D_{X|Y}=\Delta_X-\Delta_Y$.

| Placement | Edge | Meaning |
|---|---|---|
| $L$ | $-(m+1)$ | Left, $m\ge1$ intervening strong edges |
| $R$ | $m+1$ | Right, same distance |
| $B$ | $N/2$ | Opposite, even rings only |

**Paired theorem for review.** At $b=a$ the first nonzero derivatives are

$$
D_{R|Y}^{(2m+1)}=-\sqrt3 h,\qquad
D_{L|Y}^{(2m+3)}=4(m+1)\sqrt3 h.
$$

Take $Y=U$ for $N\ge2m+4$ or $Y=B$ for even $N\ge2m+6$. Every lower derivative, including order zero, vanishes for its respective contrast. The next table also records the boundary cases. Each entry gives the order and derivative divided by $\sqrt3 h$, for the paired kick only.

| Size and reference | Left | Right |
|---|---|---|
| $N\ge2m+4$, uniform | $2m+3,\ 4m+4$ | $2m+1,\ -1$ |
| Even $N\ge2m+6$, opposite | $2m+3,\ 4m+4$ | $2m+1,\ -1$ |
| $N=2m+4$, opposite | $2m+3,\ 4m+5$ | $2m+1,\ -1$ |
| $N=2m+3$, uniform | $2m+3,\ 8m+6$ | $2m+1,\ -1$ |
| $N=2m+2$, uniform | $2m+1,\ -1$ | $2m+1,\ -1$ |
| $N=2m+2$, opposite | Identically zero | Identically zero |

\newpage

## 2. Arrival orders and nonlinear terms

Write $\nu(u)$ for the first nonzero derivative index of an analytic function, taking $\nu(0)=\infty$ for the zero germ. Let $X$ solve the uniform system and $z=Y-X$ denote the change of trajectory under one altered edge. For $x=X_j-X_i$ and $\eta=z_j-z_i$ the exact difference equation is

$$
\dot z_i=b_i+\sum_{j\sim i} A_{ij}(z_j-z_i),\quad
A_{ij}=w^Y_{ij}\int_0^1 f'(x+s\eta)\,ds.
$$

Only the endpoints $p,q$ of the changed edge are forced. With $y=X_q-X_p$, $b_p=-hf(y)$ and $b_q=-hf(-y)$. This identity follows by adding and subtracting the altered weights acting on $X$.

**Arrival lemma.** More generally, consider an analytic solution with $z(0)=0$ on a finite graph satisfying

$$
\dot z_i=b_i-d_i z_i+\sum_{j\sim i} A_{ij}(z_j-z_i).
$$

The coefficients and sources are analytic along the solution. The extra diagonal $d_i$ is zero in the defect equation but can be nonzero for the path in Section 3. Choose integers $s_i\ge1$ with $\nu(b_i)+1\ge s_i$, allowing $s_i=\infty$ for an identically absent source. Thus $s_i$ bounds the earliest order in the state after integrating the forcing once. Give $j\to i$ a positive integer cost $c_{ij}$ satisfying $\nu(A_{ij})\ge c_{ij}-1$. Let $L_i$ be the minimum of a source order plus the cost of a directed path from that source to $i$, allowing the empty path. Then $\nu(z_i)\ge L_i$.

**Proof.** Simultaneously for every node, suppose the required zeros hold through order $r-1$, starting with $z(0)=0$. For $1\le r<L_i$ differentiate the equation $r-1$ times. A nonzero neighbor term with $k$ derivatives on $A_{ij}$ requires $k\ge c_{ij}-1$ and $r-1-k\ge L_j$. Thus $r\ge L_j+c_{ij}\ge L_i$, impossible. Since $L_i\le s_i$, the forcing term vanishes too. Every diagonal term uses only derivatives of $z_i$ strictly below $L_i$, even at $r=L_i$. This proves the bound by induction.

For finite $L_i$ the same inequalities at equality force $k=c_{ij}-1$ on any contributing edge. With derivatives evaluated at zero,

$$
z_i^{(L_i)}
=\mathbf{1}_{s_i=L_i} b_i^{(L_i-1)}
+\sum_{\substack{j\sim i\\L_j+c_{ij}=L_i}}
\binom{L_i-1}{c_{ij}-1} A_{ij}^{(c_{ij}-1)} z_j^{(L_j)}.
$$

All terms on the right involving $z$ have smaller arrival index. Sum ties before asserting nonvanishing. A minimizing edge of cost one with slope $+1$ preserves the derivative exactly. For $Q_i=d_i+\sum_j A_{ij}$ the diagonal propagator is $\exp(-\int_s^\tau Q_i(u)\,du)=1+O(|\tau-s|)$ uniformly for $0\le s\le\tau$ near zero. Its correction adds at least one order after integration.

**Nonlinear check.** For an untouched interior edge, $A_{ij}=1+O(x)+O(\eta)$. On the left return from $-j-1$ to $-j$, $1\le j<m$, the bounds below give $x=O(\tau^{j+1})$ and $\eta=O(\tau^{2m+1-j})$. Thus $x\eta=O(\tau^{2m+2})$ and $\eta^2=O(\tau^{4m+2-2j})=O(\tau^{2m+4})$. This interior range is empty for $m=1$. The estimates follow from the arrival bounds below.

\newpage

## 3. Uniform motion and the left contrast

For Sections 3–4 assume $N\ge2m+3\ge5$. Define $v=f(a)+f(b+a)=(4+2\cos b)/\sqrt3$, $F=f(b)$ and $P=f'(-b)$. Since $f(-a)=f'(a)=0$, $f'(-a)=-1$ and $f(a)=\sqrt3$, the paired velocities at $-1,0,1,2$ are respectively $0,\sqrt3,\sqrt3,\sqrt3$ with all others zero.

**Outward induction.** Delete nodes 0 and 1 temporarily and regard their trajectories as boundary data on the remaining path. For $(i,k)=(-1,0)$ or $(2,1)$ the boundary flux splits exactly as

$$
f(X_k-X_i)=f(X_k)-d_i X_i,\qquad
d_i=\int_0^1 f'(X_k-sX_i)\,ds .
$$

At $-1$ the source $f(X_0)$ has zero constant and derivative $f'(-a)v=-v$. At 2 the source $f(X_1)$ has constant $F$. The remaining interior interactions factor as their gap times an analytic coefficient equal to one at zero.

Apply Section 2 on this path with source orders 2 at $-1$ and 1 at 2 and unit costs. At node $-j$, $1\le j\le N-2$, the bound is $\min(j+1,N-1-j)$. A unique left minimum gives derivative $-v$, a unique right minimum gives $F$, and ties give their sum. An interior gap feeding a node of bound $p$ has order at least $\max(1,p-1)$, so its square integrates strictly above $p$.

For $p=-m,q=-m-1$, $N\ge2m+3$, the first possible derivative of $y=X_q-X_p$ is at $m+1$, with value $H=v$ for $N\ge2m+4$ and $H=v+F$ for $N=2m+3$. At the tight odd size, $p$ receives $-v$ from the left and $q$ receives $F$ from the right at that order. The tie is across the gap, with a unique minimizing source at each endpoint. Thus $b_p^{(m+1)}=-hH$ and $b_q^{(m+1)}=hH$, with lower forcing derivatives zero. Section 5 proves $H>0$ in both cases. The quadratic forcing in $y$ enters the endpoints no earlier than $2m+3$, before adding return costs.

**Return induction.** Set $s_p=s_q=m+2$, with all other source orders infinite. Use cost 1 everywhere except cost 2 on $-1\to0$. Indeed $g=A_{0,-1}$ satisfies $g(0)=0$ and $g'(0)=f''(a)(-v)=2v/\sqrt3$, since $\dot z(0)=0$ by the initially zero defect gap. The lemma now gives $L_p=L_q=m+2$ and $z_p^{(m+2)}=-hH$, $z_q^{(m+2)}=hH$. For $0\le j<m$ the unique shortest return to $-m+j$ takes $j$ steps from $p$. The other endpoint requires at least $j+1$ steps or $N-1-j$ around the ring. Each minimizing slope is $+1$, so

$$z_{-m+j}^{(m+2+j)}=-hH.$$

By the path table in Section 4, at node 0 only the final gate contributes at order $2m+3$, giving $z_0^{(2m+3)}=-(2m+2)(2v/\sqrt3)hH$. Section 4 accounts for the other target.

\newpage

## 4. Competing paths and the right contrast

**Left defect.** From the two source endpoints the least return costs are as follows. Every entry excludes the common source order $m+2$.

| Source | To 0 | To 1 |
|---|---|---|
| $p=-m$ | $m+1$ | $\min(m+2,N-m-1)$ |
| $q=-m-1$ | $\min(m+2,N-m-1)$ | $\min(m+3,N-m-2)$ |

These are obtained by counting both simple arcs and charging the final left gate one extra step. Repeating an edge costs strictly more. For $N\ge2m+4$ the only contribution through $2m+3$ is the one at 0. Thus, for arbitrary real $b$,

$$D_{L|U}^{(2m+3)}=hCv,\qquad C=4(m+1)v/\sqrt3.$$

For $N=2m+3$, $q$ also reaches 1 at that order with final slope $P$. This gives the tight odd formula in Section 5. A zero $P$ removes this term. On an open nearest-neighbor path containing the entire segment $-m-1,\ldots,1$, removing the alternate arc gives the same left formula $hCv$ against the uniform path.

**Right defect.** Let $p=m+1,q=m+2$ and $N\ge2m+3$. The outward bound at $p$ is $\min(N-m,m)=m$, giving $X_p^{(m)}=F$. At $q$ it is $\min(N-m-1,m+1)=m+1$, so $X_q$ vanishes through $m$. The forcing at $p$ therefore gives $z_p^{(m+1)}=hF$ and the other endpoint gives $-hF$. Use unit costs as lower bounds here. From $p$ the distance to 1 is $m$. From $q$ to 0 the arc through $-1$ has $N-m-2\ge m+1$ edges, or cost $N-m-1$ if one charges the extra gate step. The arc through $p$ has $m+2$ edges. Both exceed $m$. The routes from $p$ to 0 and $q$ to 1 cost at least $m+1$. The unique shortest path to either observed node ends at 1, with $m-1$ unit slopes and final slope $P$. Consequently

$$D_{R|U}^{(k)}=0\quad(k<2m+1),\qquad D_{R|U}^{(2m+1)}=hPF.$$

For $b=a$, $F=v=\sqrt3$ and $P=-1$. This proves the right formula even at $N=2m+3$. For general $b$, $PF=0$ precisely at $b\equiv0,\pi/3,-2\pi/3$ modulo $2\pi$. At these angles the displayed right derivative is zero. This right-defect calculation leaves later orders open. Section 5.1 classifies only the opposite defect relative to $U$.

\newpage

## 5. The opposite reference and boundary cases

**Opposite baseline.** Write $N=2n$ with $n\ge3$. For the opposite edge $(n,n+1)$ the outward bounds are $n-1$ and $n$. Only the first endpoint contributes to the gap across that edge at order $n-1$, with node derivative $F$. The two defect endpoint changes therefore vanish below order $n$ and at order $n$ have values $+hF,-hF$ respectively. The path from $n$ to 1 costs $n-1$ and ends with slope $P$. The path from $n+1$ to 0 costs $n$ including the extra gate cost. Crossed returns cost at least $n$. Thus

$$D_{B|U}^{(k)}=0\ (k<N-1),\qquad D_{B|U}^{(N-1)}=hPF.$$

There is no alternating sign because each intermediate off-diagonal slope is $+1$. At the three exceptional angles this is a vanishing coefficient. For even $N\ge2m+6$, subtracting $D_{B|U}$ from either uniform contrast leaves every stated leading derivative unchanged.

**Tight even boundary, $N=2m+4$.** Here $N-1=2m+3$. Baseline subtraction gives

$$D_{L|B}^{(2m+3)}=h(Cv-PF).$$

For the paired kick this is $(4m+5)\sqrt3 h$. At $N=12,m=4$, the multipliers against $U$ and $B$ are 20 and 21 respectively. The extra unit comes entirely from the reference. The right leading order is unaffected.

**Tight odd boundary, $N=2m+3$.** The outward gap derivative changes to $H=v+F$. The tied return to 1 contributes $hPH$, whereas node 0 contributes $-hCH$. Hence

$$D_{L|U}^{(2m+3)}=h(v+F)(C+P).$$

All lower derivatives vanish by the path bounds. At $N=5,m=1$, the paired and single-node values are $14\sqrt3 h$ and $34\sqrt3 h$.

**Nonvanishing.** For every real $b$, $v\ge2/\sqrt3$, $|P|\le2/\sqrt3$, $|F|\le\sqrt3$. Hence $Cv\ge32/(3\sqrt3)$ and $Cv-PF\ge32/(3\sqrt3)-2>0$. Also $v+F=(5+2\sin(b+\pi/6))/\sqrt3\ge\sqrt3$ and $C+P\ge16/3-2/\sqrt3>0$. In these three left cases the factors multiplying $h$ are positive. Hence the displayed derivatives are nonzero, positive for $\kappa<1$ and negative for $\kappa>1$. In the arrival recurrence no minimizing return used for these values crosses the altered edge. A path crossing it can start instead at the other endpoint at the same source order and save a step. Thus no additional factor of $\kappa$ enters, even at deletion.

**Coincidence.** If $N=2m+2$, both placements equal $B$. Both contrasts against $B$ vanish identically. This includes $N=12,m=5$. Against $U$ both placements instead have all derivatives below $2m+1$ zero and derivative $hPF$ at that order by the opposite-edge calculation. This is the first nonzero order only if $PF\ne0$. In particular the paired left delay disappears at this size.

**Four-node endpoint.** For $m=1,N=4$ the preceding opposite-edge argument assumed $n\ge3$, so check $B=(2,3)$ directly. In $U$, $\dot X_2=F$, $\dot X_3=0$ at zero. The defect gap starts at zero, hence $\dot z(0)=0$. Differentiating once gives $z_2^{(2)}=hF$, $z_3^{(2)}=-hF$, $z_0^{(2)}=z_1^{(2)}=0$. Differentiating again gives $z_1^{(3)}=hPF$ and $z_0^{(3)}=0$ since $f'(a)=0$. This establishes the same floor result without assuming separated boundary nodes.


\newpage

## 5.1. Where the opposite-edge coefficient vanishes

This classification concerns $D_{B|U}$ on every even ring $N=2n\ge4$ at the stated tuning. It therefore also covers $D_{L|U}$ and $D_{R|U}$ when $N=2m+2$, where all three placements coincide. It does not transfer to distinct left and right placements. Assume $h\ne0$. Angles are modulo $2\pi$.

| $b$ | First order | Ordinary derivative at that order |
|---|---|---|
| $PF\ne0$ | $N-1$ | $hPF$ |
| $0$ | $N$ | $2\sqrt3\,h$ |
| $\pi/3$ | $N$ | $8(N-1)h/\sqrt3$ |
| $-2\pi/3$ | None | Identically zero |

**Path bookkeeping.** Put $p=n$, $q=n+1$ and $y=X_q-X_p$. The direct paths from $p$ to 1 and $q$ to 0 have $n-1$ edges each. Each crossed route has at least $n$ edges. Every route from the exterior must enter $\{0,1\}$ through $2\to1$ or $-1\to0$, even if it then continues to the other target. Entry costs one extra step when the incoming slope vanishes at zero. Interior edges on the direct paths have unit slope. These counts include $n=2$, when both direct paths have a single edge.

**Zero second kick.** For $b=0$, $F=0$, $P=1$ and $v=2\sqrt3$. The full boundary flux at node 2 is $f(X_1-X_2)$. Section 3 splits this exactly as $f(X_1)-d_2 X_2$. The source $f(X_1)$ vanishes initially. Although $f'(0)=1$, its time derivative at zero is $f'(0)\dot X_1(0)=0$ since $\dot X_1(0)=f(-a)=0$. The full flux also has zero initial time derivative because $\dot X_2(0)=F=0$. Thus the integrated source order at 2 is at least three. At $-1$ the integrated source order is two with derivative $-v$. Applying the path lemma gives $X_q^{(n)}=-v$ and $X_p^{(j)}=0$ for $j\le n$. In endpoint order $(q,p)$ the hop counts are $(n-2,n-1)$ from the left source and $(n-1,n-2)$ from the right source. This count also applies to the two adjacent boundary nodes at $n=2$, using the exact boundary split in Section 3.

Thus $y^{(n)}=-v$ with lower derivatives zero. The defect sources give $z_p^{(n+1)}=hv$ and $z_q^{(n+1)}=-hv$. Only $p$ reaches 1 at order $2n$, with slope one throughout. The return to 0 pays the additional gate step. This proves the second row.

**Sixty degrees.** For $b=\pi/3$, $F=2/\sqrt3$, $v=5/\sqrt3$ and $P=0$. Section 5 gives $z_p^{(n)}=hF$ and $z_q^{(n)}=-hF$, including the direct four-node calculation. The final slopes satisfy $A_{1,2}(0)=P=0$ and $A_{0,-1}(0)=f^\prime(a)=0$. Since $\dot X_1(0)=1/\sqrt3$, $\dot X_2(0)=F$ and $\dot z(0)=0$, their first derivatives are

$$
A'_{1,2}(0)=f''(-b)(F-\dot X_1(0))=2/3,\qquad
A'_{0,-1}(0)=2v/\sqrt3=10/3.
$$

Both direct paths have cost $n$ and crossed paths cost at least $n+1$. From $p$ to 2 and from $q$ to $-1$, there are $n-2$ unit-slope hops along the respective direct paths. The other endpoint needs at least one more hop in each case. Thus

$$z_2^{(2n-2)}=hF,\qquad z_{-1}^{(2n-2)}=-hF.$$

At $n=2$ these are the source values themselves. At each final gate Section 2 supplies a factor $\binom{2n-1}{1}=2n-1$. All derivatives below $2n$ vanish at both targets. Subtracting their oppositely signed contributions gives

$$D_{B|U}^{(2n)}=(2n-1)hF(2/3+10/3)=8(2n-1)h/\sqrt3.$$

**Equal initial phases and identical trajectories (Pharos).** For $b=-a$, let $X$ be the uniform trajectory. The reflection $i\mapsto1-i$ preserves the initial state and uniform dynamics. It swaps 0 with 1 and $n$ with $n+1$. Uniqueness gives $X_0=X_1$ and $X_n=X_{n+1}$ for all time. The bounded smooth vector field gives global solutions.

Changing the opposite edge weight from one to $\kappa$ changes the two endpoint velocities along $X$ by $(\kappa-1)f(0)=0$ and leaves all other velocities unchanged. Thus $X$ also solves the altered system from the same initial data. Uniqueness now gives

$$\theta_i^B(\tau)=\theta_i^U(\tau)\quad\text{for every node and every time}.$$

For $b=-a+2\pi k$, $k\in\mathbb Z$, periodicity shifts node 1 by the same constant in each solution. Both unwrapped gaps are $2\pi k$ and $D_{B|U}\equiv0$. This identity holds in the noiseless model at any lag when $\theta_0(0)\equiv\theta_1(0)\pmod{2\pi}$ and the remaining phases are zero as specified. The common angle is arbitrary. Exact reflection symmetry and the compensation $f(0)=0$ are used at different steps. If $f(0)\ne0$, the endpoint velocity change would already be nonzero for $\kappa\ne1$. The argument makes no robustness claim under symmetry-breaking perturbations. No measurement based solely on the phase history can identify the opposite weight in this trial. Direct inspection of that weight or a new probe that drives a gap across the edge is a different experiment.

**Scope relative to Section 4.** When $N=2m+2$, both placements are $B$. For $N>2m+2$, reflection exchanges distinct placements. At $b\equiv-a\pmod{2\pi}$ this gives $D_{R|U}=-D_{L|U}$, without requiring either to vanish. For instance, at the stated tuning and $N\ge2m+4$, Section 4 gives $D_{L|U}^{(2m+3)}=4(m+1)\sqrt3\,h$. For the opposite-sign pair $b=a$, Section 6 instead uses reflection with phase negation, giving $D_{R|U}(\tau;\lambda)=D_{L|U}(\tau;-\lambda)$.

\newpage

## 6. Symmetry, detuning and limits

**Paired reflection.** For $b=a$ the transformation $\phi_i=-\theta_{1-i}$ preserves the initial state and unwrapped gap, maps $e$ to $-e$, and reverses $\lambda$ since $f_\lambda(-x)=-f_{-\lambda}(x)$. Uniqueness gives $D_{L|U}(\tau;\lambda)=D_{R|U}(\tau;-\lambda)$ on either parity. The same holds for $B$ when defined. Reflection at zero lag gives equal contrasts at all times.

**Single and double cancellations.** In this paragraph vary the paired angle $0<a<\pi$ and lag, with $m=1$, $N\ge8$ even and baseline $B$. Both first and second derivatives of each contrast vanish. The third derivatives are

$$
D_{L|B}^{(3)}=-h f(-a) f'(a),\qquad
D_{R|B}^{(3)}= h f(a) f'(-a).
$$

Indeed the neighbor's initial velocity supplies the defect's second derivative, and its receiving slope supplies the third. The opposite edge is too distant to enter. Left zeros occur along $\lambda=\cot(a/2)$ or $\lambda=-\cot a$. Their intersection requires $1+2\cos a=0$, hence $a=2\pi/3$ and $\lambda=1/\sqrt3$. Right zeros follow by lag reversal. At fixed $120^\circ$ the left third derivative is $-\sqrt3 h(\sqrt3\lambda-1)^2/4$. At that angle the two left factors vanish together, so there is no left single-zero example there.

| Paired angle | Lag | Left order vs B | Right order vs B |
|---|---|---|---|
| $90^\circ$ | $0$ | 4 | 4 |
| $100^\circ$ | $\cot 50^\circ$ | 4 | 3 |
| $100^\circ$ | $-\cot 100^\circ$ | 4 | 3 |
| $120^\circ$ | $1/\sqrt3$ | 5 | 3 |

The table records specific $N=12$ controls. A single vanishing factor alone does not prove fourth order everywhere on its curve. A general classification of later orders off tuning remains open.

**Evidence and limits.** The three exact scripts check selected exact derivatives using known targets. The 66 original checks, 42 boundary and control checks, and 15 exceptional-angle checks use the same recurrence. These selections do not cover the entire blind protocol. A separate 80-digit Pharos script reproduced 552 numerical checks against known targets. Its additional full-state comparisons are finite checks. The earlier 364 contrasts form one non-blind audit. Neither computation replaces the argument for arbitrary distance. The derivative orders concern local output differences. The equal-phase case in §5.1 separately establishes a global trajectory identity under exact symmetry. It establishes no noise threshold, finite-time detection advantage, accessibility, intervention cost, retention or novelty. No CD-003 outcome trial was run. CD-001 and CD-002 are complete with zero of three registered predictions supported. Public v1.0 remains unchanged.
