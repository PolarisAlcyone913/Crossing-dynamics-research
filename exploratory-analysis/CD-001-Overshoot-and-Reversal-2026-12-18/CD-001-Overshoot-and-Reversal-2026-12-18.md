# CD-001 | Starting past equilibrium and reversing direction

**Crossing Dynamics · 18 December 2026 · Exploratory council note**

Angela South (Polaris Alcyone) and Casper Lightborne. Pharos Claude proposed the equilibrium check. The comparison argument below is a new deduction for council review. The original determination stands.

## The result in one example

At A on the 12-node ring with weak coupling 0.7, the 150° kick puts the oriented central gap at 300°. Its initial speed is +0.212436 radians per time unit. The saved successful endpoint is near 316.549891°. A comparison of just those two angles shows a net increase.

Yet the exact equations force the gap to turn back at least once. The flanking gap starts at 150° and finishes near 28.78° in the archive. At a 90° flank the central gap velocity is at most −0.6 radians per time unit. No precise crossing time can be recovered from these records.

The 175° kick on that same ring starts at 350° and approaches the same lifted equilibrium. **Both cases must reverse locally. Only the 175° case starts above the destination.**

## What the original run establishes

I checked the 1,692-record archive attributed to source commit `c27809a`, including all 1,260 primary signed trials. The 294 successful primary trials have 588 saved outbound endpoints at step sizes 0.05 and 0.025. Homogeneous controls are excluded from those 294. All counts below are for signed trials. The step sizes are numerical checks, and signs are paired by symmetry.

| Kicked edge | Weak coupling | Successful trials | Initial gap above equilibrium | Other successes |
|---|---:|---:|---:|---:|
| A | 0.5 | 0 | 0 | 0 |
| A | 0.7 | 36 | 18 | 18 |
| A | 0.9 | 60 | 12 | 48 |
| B | 0.5 | 66 | 10 | 56 |
| B | 0.7 | 66 | 10 | 56 |
| B | 0.9 | 66 | 10 | 56 |
| **Total** | | **294** | **60** | **234** |

At equilibrium the magnitude $q$ of the sine current is the same on every bond. On the one-turn branch with all principal bond angles below $90^\circ$ in magnitude, let $\alpha$ be the weak-bond angle magnitude and $\beta$ the ordinary one. With weak coupling $k$,

$$
\alpha=\arcsin(q/k),\qquad \beta=\arcsin(q),\qquad
\alpha+(N-1)\beta=2\pi.
$$

The sum increases strictly with $q$ from zero to more than $2\pi$ on $[0,k]$ for each of the nine rings. A scalar bisection gives the unique solution on this branch. Orient the phases by the sign of the kick so that the initial unwrapped central gap is $2|d|$. Choose the lift carrying the extra turn on the kicked edge. Then

$$
\Delta_{\rm eq}=2\pi-\alpha\quad\text{at A},\qquad
\Delta_{\rm eq}=2\pi-\beta\quad\text{at B}.
$$

I checked that choice of lift against every unwrapped bond in every successful saved outbound endpoint. The largest absolute central discrepancy was $2.145\times10^{-8}$ radians or less, about $0.00000123^\circ$. The closest initial gap to the calculated target missed it by $0.0351055^\circ$ at A, $N=20$, $k=0.9$, $|d|=170^\circ$.

**Pharos's check gives 60 matches and 234 matching exclusions, with zero discrepancies at either resolution.** Conditional on reaching this branch, the equilibrium comparison reproduces exactly which endpoints fell below their starting gaps. It is a consistency check on the endpoint interpretation. It supplies no independent prediction of which kicks succeed.

## Why a reversal has a different count

Three questions can be scored separately.

1. **Initial overshoot.** Was the starting angle above the eventual equilibrium angle on this lift?
2. **Local reversal.** Did the initially positive central gap velocity ever become strictly negative?
3. **Winding retention.** Does the settled ring have the imposed winding? A stronger question asks whether winding stayed unchanged throughout the path. Endpoints alone answer only the settled version.

The first count is 60 among successes. For the second question the following argument covers all 294 successful starting conditions and 18 unsuccessful ones. It concerns the exact continuous equations. The original run saved no intervening trajectories. These are deductions about the starting conditions, not observations of 312 recorded peaks.

### Direct argument

Use radians in the equations. Sign normalization and reflection symmetry give the two kicked phases $-x,x$. Write $y,z,\ldots$ for successive neighbors outward from $x$ along its half of the ring, and $f=x-y$. For A the central strength is $K_c=k$, and for B it is $K_c=1$. The two bonds immediately outward from $x$ have unit strength at both locations. The far end of the half-ring couples to its reflected negative through a positive-strength edge.

$$
\Delta=2x,\qquad
\dot x=-K_c\sin(2x)-\sin f,\qquad
\dot y=\sin f-\sin(y-z).
$$

Initially $x=|d|$ and every other phase on that half is zero. On the tested grid $\dot x(0)>0$ for 114 A trials and 198 B trials. The 18 unsuccessful members are A at $k=0.7$ with magnitudes 140° and 145°, and A at $k=0.9$ with magnitude 125°, each at both signs and three sizes.

Suppose $\dot x$ stays nonnegative until the first time $f=\pi/2$, or forever if no such time exists. Before that point $x<\pi$ and the remaining phases lie between 0 and $y<\pi/2$. To see this, while $x<\pi$ and $f>\pi/2$, the other neighbors at zero have nonnegative derivatives and at $y$ have nonpositive derivatives. The last node receives a term $-K_{\rm far}\sin(2\theta_{\rm last})\le0$ at the upper face. Also

$$
\dot y\ge\sin(x-y)-\sin y>0
$$

because $\pi/2<x-y<\pi-y$. Thus the bounds persist from the initial state. A first arrival at $x=\pi$ would give $\dot x=-\sin y<0$ since $y$ is then positive.

If the flank never reaches $\pi/2$, monotonicity and boundedness give limits $X,Y$ for $x,y$ with $Y>0$. If $X=\pi$, then $\dot x$ tends to $-\sin Y<0$. If $X<\pi$, the lower bound on $\dot y$ tends to a positive number. Both alternatives contradict the assumption. Hence the flank must reach $\pi/2$ under that assumption.

At the first such instant,

$$
\dot\Delta=-2K_c\sin(2x)-2\le 2(K_c-1).
$$

- **A.** The bound is strictly negative. All 114 outward starts must reverse, including all 96 successful A trials.
- **B at $|d|\ge135^\circ$.** Equality requires $x=135^\circ$. Starting at or above that value with strictly positive initial speed makes equality impossible under the assumption. This covers 162 B trials.
- **B at 125° and 130°.** Equality would require arriving at precisely $x=135^\circ,y=45^\circ$ without any previous decrease in $x$. The comparison below excludes both starts. This last step covers the remaining 36 B trials.

The contradiction forces a negative derivative while the flank is still greater than 90°. Up to the first reversal, the central gap stays between $\pi$ and $2\pi$, the flanks stay below $\pi$, and all other bond magnitudes stay below $\pi$, including twice the last phase. No bond crosses a wrapping cut before that reversal. That proves the initial winding survives through the first local turn. A later change of winding could occur through any bond reaching a wrapping cut.

### Verification of the two borderline B magnitudes

Assume the exceptional arrival above. Then $x\le3\pi/4$, $0\le y\le\pi/4$ and $\dot y>0$ throughout the approach. Put $P=\pi/4$ and $C=18/25$. The following bound controls the next neighbor.

$$
0\le z\le C y^2.
$$

For the upper bound, constrain all phases beyond $y$ on this half-ring by the same moving ceiling $C y^2$. On that ceiling their derivatives are nonpositive except possibly at $z$, where $\dot z\le\sin(y-Cy^2)$. Since $\sin f\ge\cos(P-y)$ there, the ceiling moves at least as fast as $z$ provided

$$
(1+2Cy)\sin(y-Cy^2)\le 2Cy\cos(P-y).
$$

This follows from $\sin s\le s$ and $\cos(P-y)\ge0.707+0.372y$ by concavity. After dividing by $y>0$ the sufficient inequality reduces to $0.01808-0.18432y+1.0368y^2>0$, whose discriminant is negative. At $y=0$ the original inequality holds with equality. The vector field is smooth, so the inward boundary condition preserves the ceiling starting from zero.

Read the putative approach backward using $v=P-y$ as the independent variable. Set $u=3P-x$. The exceptional point gives $u(0)=0$ and the original kick gives $u(P)=3P-|d|$. Nonnegative $\dot x$ and $f\ge\pi/2$ imply $0\le u\le v/3$. Along this curve,

$$
\frac{du}{dv}=\frac{\cos(2u)-\cos(v-u)}
{\cos(v-u)-\sin(y-z)}.
$$

Write $F_-$ for the right side with $z=Cy^2$ and $F_+$ for the right side with $z=0$. The numerator is nonnegative and both denominators are positive. Thus $F_-\le du/dv\le F_+$. Two explicit bounding functions suffice.

$$
L(v)=\frac{0.245v^3}{1+0.57v^2},\qquad
H(v)=\frac{(2/3)v^3}{1+(5/4)v}.
$$

Both start at zero and stay in $[0,v/3]$. The accompanying rational certificate checks $L'(v)\le F_-(L(v),v)$ and $H'(v)\ge F_+(H(v),v)$ over the entire interval. The scalar comparison principle then gives $L\le u\le H$. In particular,

$$
5^\circ<L(P)\approx5.03163^\circ\le u(P)\le H(P)\approx9.33797^\circ<10^\circ.
$$

The required deficits would be 10° and 5° respectively. Neither is possible. The bounding functions were chosen to exclude those grid points. They do not locate a special continuous kick angle or prove that a tangency exists between them.

### How to check the inequalities

For either bounding function $b$, set $r=b(v)/v$, with the continuous value zero at $v=0$. Cancel $v^2$ using $\operatorname{sinc}(t)=\sin(t)/t$, extended by continuity at zero.

$$
\frac{\cos(2b)-\cos(v-b)}{v^2}
=\frac{(1+r)(1-3r)}{2}
\operatorname{sinc}\left(\frac{v(1+r)}2\right)
\operatorname{sinc}\left(\frac{v(1-3r)}2\right).
$$

The checker divides $v/P\in[0,1]$ into 256 closed intervals. All interval endpoints and sign tests use exact fractions. The ratio $r$ increases and $b'(v)/v^2$ decreases for each function, directly from the formulas. The trigonometric arguments are in $[0,1]$. Alternating Taylor bounds give $1-t^2/6\le\operatorname{sinc}(t)\le1$, $1-t^2/2\le\cos t\le1-t^2/2+t^4/24$, and $t-t^3/6\le\sin t\le t-t^3/6+t^5/120$. The checker also bounds $P$ by Machin's identity. The smallest certified signed margins after cancellation and multiplication by the denominators exceed 0.00693 and 0.08271 respectively. This covers the intervals between the endpoints as well.

## Reproduction and scope

Run the first command to verify the comparison inequalities alone. The second adds the static equilibrium and raw archive checks. Both use standard Python 3.9 or later. No simulation module is imported, and neither command writes to the archive.

```sh
python3 -B cd001_overshoot_check.py
python3 -B cd001_overshoot_check.py /path/to/01-original-run/raw_trials.jsonl
```

The expected SHA-256 of the original raw file is `66626956293ccfe651584abbffecea6c5165991967e92d2b0ad2f76135cca4ee`. The model and intervention are given in `cdsim/core.py` and `cd001.py` at `c27809a`. Archive comparisons use floating-point arithmetic. The comparison certificate uses exact rational inequalities, with decimals only for displaying its output.

**For the ledger.** Initial displacement relative to a specified destination, reversal of a local velocity, and eventual winding are separately measurable. The existence of a first local turn cannot distinguish the 294 successes from the 18 failures in this outward-moving subset. Its timing and size remain candidate measurements. No new experiment, independent numerical replication, change of registered verdict, or broader claim of predictive advantage follows from this audit.

