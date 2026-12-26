---
title: "Exponential mixing of the three-mode energy cascade"
author: "Xinglang Zhang and Zhiqing Cui"
date: "26 December 2026"
geometry: margin=23mm
fontsize: 11pt
---

# Statement

We answer [PC-2817](https://openrsi.foundation/openrsi-physics/commons/p/PC-002817/) affirmatively. In fact the conclusion holds for every $\gamma,T_1,T_3>0$. We use the coefficients in the question, from Hani, Li, Nahmod and Staffilani [1, Eq. (1.8)]. Write $y=I_2$, $x_j=I_j$ for $j=1,3$, $\theta_j\in\mathbb T=\mathbb R/(2\pi\mathbb Z)$ and set
$$
 X=x_1+x_3,\quad H=y+X,\quad h=\sum_j x_j\sin\theta_j,
 \quad d_j=1+2\cos\theta_j,\quad B_j=-x_j-2\sum_k x_k\cos\theta_k.
$$
Throughout, sums over endpoints use $1,3$. With four independent standard Brownian motions the dynamics is
$$
 \begin{aligned}
 dx_j&=[2yx_j(\sin\theta_j-\gamma)+\gamma(T_j-x_j^3)]dt
                   +\sqrt{\gamma T_j x_j/2}\,dW_j,\\
 dy&=-2yh\,dt,\\
 d\theta_j&=(yd_j+B_j)dt+\sqrt\gamma\,g(y)\,dD_j .
 \end{aligned}                                                        \tag{1}
$$
Assume $g\in C^2$, $g\ge1$, $g=1$ on $[0,1]$ and $g(y)=\sqrt y$ on $[2,\infty)$.

**Theorem.** On positive actions the process has a unique invariant probability $\pi$. There are $C,\kappa,\lambda,\alpha>0$ depending only on the parameters and $g$ such that for every initial point $p$ and every $t\ge0$,
$$
 \|P_t(p,\cdot)-\pi\|_{\rm TV}
 \le C(1+e^{\lambda H(p)}+y(p)^{-\alpha})e^{-\kappa t}.                  \tag{2}
$$

The source proves a polynomial rate in a temperature regime and raises exponential convergence. Our proof uses two different averages. At high middle action the useful variable is the product $yx_j$. Near zero middle action the full stationary entropy balance on the boundary fixes the sign of the logarithmic drift. This avoids identifying a conditional phase distribution with a stationary distribution for frozen endpoint actions.

# A nonsingular realization

Replace each $x_j$ by $|Z_j|^2$ with $Z_j\in\mathbb R^8$ and let
$$
 dZ_j=[y(\sin\theta_j-\gamma)-\gamma |Z_j|^4/2]Z_j\,dt
                        +\sqrt{\gamma T_j/8}\,d\mathcal W_j .             \tag{3}
$$
The two vector Brownian motions and the phase Brownian motions are independent. Itô's formula gives (1), since the trace term is $\gamma T_j$ and the radial quadratic variation is $\gamma T_j x_j/2$. The normalized radial noises together with the two phase noises are a standard four-dimensional Brownian motion by their quadratic covariations, up to the localization below. The generator $L$ satisfies
$$
 LH=\gamma\sum_j(T_j-2yx_j-x_j^3),\qquad
 \Gamma(H)=\sum_j\gamma T_j x_j/2,                                    \tag{4}
$$
where $\Gamma$ denotes instantaneous quadratic variation. Local existence and localization using $LH\le\gamma\sum T_j$ give nonexplosion. Positive $y$ stays positive since $d\log y=-2h\,dt$. Positive $x_j$ stays positive as well. Indeed $L(x_j^{-1})=-\gamma T_j/(2x_j^2)-2y(\sin\theta_j-\gamma)/x_j+\gamma x_j$ is bounded above on each stopped region $H\le m$. Stopping at $x_j=1/n$ and then increasing $n,m$ proves the claim. The projected law is independent of the initial orientations by rotational symmetry. The lifted state space for the mixing proof is $\mathbb R^{16}\times\mathbb T^2\times(0,\infty)$, including zero endpoint vectors.

# An exponential drift at high energy

## A finite-time corrector

Consider the circle diffusion with generator
$$
 A=(1+2\cos\theta)\partial_\theta+(\gamma/2)\partial_\theta^2
$$
and semigroup $Q_t$. For every invariant probability with density $p$ one has
$$
 2\int\sin\theta\,p(\theta)d\theta
      =\frac\gamma2\int(p')^2/p\,d\theta>0.                            \tag{5}
$$
Indeed integrate the stationary equation against $\log p$. The drift contributes $-\int(1+2\cos\theta)' p=2\int\sin\theta\,p$. The density is smooth positive by the stationary elliptic equation, and a constant density is impossible. Invariant probabilities exist by compactness, and their set is compact by the Feller property. Thus their sine means have a common positive lower bound $m$.

For one endpoint of temperature $T$, introduce $r=yx_j$ and the auxiliary generator on $r\ge0$
$$
 \mathcal B=A+[\gamma T+V(\theta)r]\partial_r
              +(\gamma T/4)r\partial_r^2,\qquad
 V(\theta)=2(\sin\theta-\gamma).
$$
We claim there is a smooth bounded $\phi(r,\theta)$, vanishing for sufficiently large $r$, and a constant $c>0$ such that
$$
 \gamma(T-2r)+\mathcal B\phi\le-c(1+r).                              \tag{6}
$$

To see this, let $p_t(\theta)=\mathbb E_\theta\exp(\int_0^t V(\theta_s)ds)$ for the circle diffusion. Define
$$
 m_t(r,\theta)=r p_t(\theta)+q_t(\theta),\qquad
 q_t=\gamma T\int_0^t Q_{t-s}p_s\,ds .
$$
Then $\partial_t m_t=\mathcal B m_t$, $m_0=r$, by $\partial_t p_t=(A+V)p_t$ and variation of constants. These identities use only smooth parabolic equations on the circle for bounded time. We show that for some sufficiently large finite $D$,
$$
 \frac1D\int_0^D m_t(r,\theta)dt\ge c_1 r+T/2+c_2                    \tag{7}
$$
with $c_1,c_2>0$ uniform in $r,\theta$. For any invariant circle law $\nu$, Jensen gives $\nu p_s\ge e^{2(m-\gamma)s}$. Fix $S$ so large that $\gamma T\int_0^S e^{2(m-\gamma)s}ds>T/2$, possible even when $m<\gamma$. The average of $q_t$ for $0\le t\le D$ dominates
$$
 \frac{\gamma T}{D}\int_0^{D-S}Q_v\left(\int_0^S p_s\,ds\right)dv.
$$
All subsequential limits of the normalized occupation measures over $[0,D-S]$, even from varying initial angles as $D\to\infty$, are invariant by translating the time interval by a fixed amount. Compactness and the strict uniform lower bound therefore give the constant $c_2$. For this fixed $D$, $p_t\ge e^{-2(1+\gamma)D}$ gives $c_1$.

First use the affine corrector $\phi_*=-2\gamma\int_0^D(1-t/D)m_t\,dt$. Integration by parts in time gives
$$
 \gamma(T-2r)+\mathcal B\phi_*=
 \gamma T-(2\gamma/D)\int_0^D m_t\,dt\le-2\gamma(c_2+c_1 r).
$$
For large $r$, the same type of negative bound holds with zero corrector. Interpolate by $\phi=\eta\phi_*$, where $\eta=\eta_0(\log((1+r)/(1+R))/N)$, $\eta_0$ is smooth, takes values in $[0,1]$, equals one on $(-\infty,0]$ and zero on $[1,\infty)$. Choose $R$ where the zero corrector already works. For $N\ge1$ the first two derivatives of $\eta$ are bounded by $C/[N(1+r)]$ and $C/[N(1+r)^2]$. The product-rule errors are bounded by $C_D(1+r)/N$, since $\phi_*$ is affine with bounded coefficients. Taking $N$ sufficiently large proves (6).

## Returning to the generator

Use one such $\phi_j$ per endpoint. Let $\zeta$ be smooth with $\zeta=0$ on $[0,1]$, $\zeta=1$ on $[2,\infty)$ and set
$$
 F=H+\frac{\zeta(y)}{y}\sum_j\phi_j(yx_j,\theta_j).
$$
Then $|F-H|\le C$. For $y\ge2$ one has exactly
$$
 L(\phi_j/y)=\mathcal B_j\phi_j
    -\gamma x_j^3\partial_r\phi_j+
    y^{-1}\{ B_j\partial_\theta\phi_j-2h(r\partial_r\phi_j-\phi_j)\}.
$$
Here the $x_j$ diffusion contributes $(\gamma T_j/4)r\partial_r^2$, and $g(y)^2=y$ gives the angular part of $A$. The last two terms together are bounded in modulus by $C(y^{-3}+X/y)$ because the derivatives have bounded support in $r$. By (4) and (6), for sufficiently large $y$,
$$
 LF\le-c'(1+yX)-\gamma\sum_j x_j^3,\qquad
 \Gamma(F)\le C(X+1/y).
$$
The quadratic variation bound uses bounded $x_j$ derivatives and angular derivatives of order $1/y$. For $y$ in a bounded interval the corrections to $LH$ are at most $C(1+X)$ by the same support property and $\Gamma(F)\le C(1+X)$. Thus for some $\lambda,c,C>0$ the function $U=e^{\lambda F}$ satisfies
$$
 LU\le-cU+C,\qquad P_t U\le e^{-ct}U+C/c.                             \tag{8}
$$
Indeed apply $LU/U=\lambda LF+\lambda^2\Gamma(F)/2$ with small fixed $\lambda$ and use cubic dissipation at large $X$. The second bound follows by localization and Fatou's lemma. We will also use, for any $0<\eta<\lambda$ and $b>0$,
$$
 \mathbb E\exp\left(\eta H_t+b\int_0^t X_sds\right)
       \le\exp(\eta H_0+C_{\eta,b}t).                                \tag{9}
$$
This follows from (4) since the cubic terms dominate any fixed multiple of $X$. The same estimate with $t$ on the right holds at any stopping time bounded by $t$, by applying the nonnegative local supermartingale inequality.

# Small middle action

## Entropy on the invariant boundary

Allow $y=0$, which is invariant. We first show that every stationary probability $\rho$ of the lifted boundary dynamics satisfies
$$
 \rho h<0 .                                                        \tag{10}
$$
The two $Z_j$ equations then evolve autonomously. Put
$$
 d\mu=C_0\prod_j \exp[-4|Z_j|^6/(3T_j)]\,dZ_1dZ_3\,d\theta_1d\theta_3.
$$
Here $C_0$ normalizes the product of both endpoint densities and uniform angular measures. The generator on the boundary has form $S+B\cdot\nabla_\theta$, with $S$ symmetric in $\mu$ and
$$
 S=\sum_j \left[\frac{\gamma T_j}{16}\Delta_{Z_j}
 -\frac\gamma2 |Z_j|^4 Z_j\cdot\nabla_{Z_j}
 +\frac\gamma2\partial_{\theta_j}^2\right].
$$
Crucially, $\operatorname{div}_\theta B=2h$. By local elliptic regularity for the stationary equation, $d\rho=f\,d\mu$ with $f$ smooth nonnegative. Also $\rho\sum_j x_j^3<\infty$ by applying stationarity to smooth nondecreasing concave truncations of $X$ with derivative one on $[0,n]$ and zero on $[2n,\infty)$, using $SX=\gamma\sum(T_j-x_j^3)$.

Here are details avoiding any entropy-integrability assumption. Let $a_n(s)$ be smooth nonnegative cutoffs supported in $(0,\infty)$ with compact support and $a_n\uparrow1$ on that interval. Define $l_n(s)=\int_1^s a_n(t)/t\,dt$, $J_n(s)=\int_0^s l_n(t)dt$, $K_n(s)=s l_n(s)-J_n(s)=\int_0^s a_n(t)dt$. Take a radial cutoff $\psi_R=\psi(X/R)$ increasing to one, with $\psi$ smooth, equal to one up to one and zero from two onwards. Multiply $Sf-\operatorname{div}_\theta(Bf)=0$ by $\psi_R l_n(f)$ and integrate by parts. This gives
$$
 \int\psi_R l_n'(f)\mathcal E(f)\,d\mu
  =\int J_n(f)S\psi_R\,d\mu-2\int\psi_R K_n(f)h\,d\mu,
$$
where $\mathcal E(f)=\sum_j[(\gamma T_j/16)|\nabla_{Z_j}f|^2+(\gamma/2)|\partial_{\theta_j}f|^2]$. The first term tends to zero at fixed $n$ because $|J_n(f)|\le C_n f$ and $|S\psi_R|\le C(1+X^3)\mathbf1_{X\ge R}$ for $R\ge1$. Since $0\le K_n(f)\le f$, first sending $R\to\infty$ and then $n\to\infty$ yields
$$
 -2\rho h=\int_{\{f>0\}}\mathcal E(f)/f\,d\mu.
$$
Equality to zero would imply $\nabla f=0$ wherever $f>0$ and also at every zero by smooth nonnegativity. A positive constant cannot solve the stationary equation because $h$ is not identically zero. This proves (10) for the actual joint boundary law, at all positive bath temperatures.

## A uniform finite-time negative average

For this subsection consider the auxiliary process obtained by replacing $y$ in the endpoint and phase coefficients by $y\wedge1$, leaving $dy=-2yh\,dt$ unchanged. Denote expectation for this process by $\widehat{\mathbb E}$. It agrees with (1) up to first hitting $y=1$ from below. It is nonexplosive on the space including $y=0$, and its semigroup preserves bounded continuous functions. This follows by localization of locally Lipschitz coefficients, using the cubic endpoint dissipation and $y_t\le y_0\exp(2\int_0^t X_sds)$. More explicitly, for each $b>0$,
$$
 \sup_{p}\widehat{\mathbb E}_p\exp\left(b\int_0^t X_s^{3/2}ds\right)
             \le C_b e^{C_b t}.                                     \tag{11}
$$
Indeed $D(X)=1-(1+X)^{-1/2}$ is bounded, increasing and concave. Its generator is at most $C-cX^{3/2}$ since the drift of $X$ is at most $C+CX-\gamma X^3/4$. Its quadratic variation rate is bounded. Applying the argument of (9) to $e^{mD}$ for sufficiently large $m$ proves (11).

We claim that there exist $t_*>0$, $a>0$ and $0<\xi<1$ such that
$$
 \widehat{\mathbb E}_p\int_0^{t_*} h_s ds\le-a
 \qquad (y_0\le\xi),                                                \tag{12}
$$
uniformly even for unbounded initial endpoint actions. Otherwise take times $t_n=n$, $y_0\le e^{-n^2}$ and initial states for which the mean integral is greater than $-1/n$. The expected normalized occupation measures on $[0,n]$ are tight. Indeed (11) and Jensen bound the averaged $X^{3/2}$ moment uniformly. Moreover $\sup_{s\le n} y_s\le e^{-n^2}\exp(2\int_0^n X_sds)$ tends to zero in probability by (11). Every weak limit is supported on $y=0$ and invariant for the auxiliary process by this continuity and translation of the averaging interval. Because $|h|\le X$, uniform integrability allows passage of the $h$ means to the limit, giving $\rho h\ge0$, contrary to (10).

For the fixed $t_*$, (11) gives a uniform exponential moment of $\int_0^{t_*}|h_s|ds$. Taylor's inequality and (12) thus give some $\alpha>0$, $0<r<1$ with
$$
 \widehat{\mathbb E}_p\exp\left(2\alpha\int_0^{t_*}h_sds\right)\le r
                     \qquad (y_0\le\xi).
$$
For the true process started at $y_0\le\xi$, the contribution to $P_{t_*}y^{-\alpha}$ from paths not reaching one is bounded by $r y_0^{-\alpha}$. On the other paths, after first hitting one the final $y^{-\alpha}$ is at most $\exp(2\alpha\int_0^{t_*} X_sds)$ computed on the true path. For $y_0>\xi$ use this same bound times $\xi^{-\alpha}$ on every path. By (9), for any fixed $0<\eta<\lambda$,
$$
 P_{t_*}y^{-\alpha}\le r y^{-\alpha}+C_\eta e^{\eta H}.              \tag{13}
$$
Since $F-H$ is bounded, the last summand is at most any chosen positive multiple of $U$ plus a finite constant. Combining (8) and (13), the function $W=U+y^{-\alpha}$ satisfies
$$
 P_{t_*}W\le r_* W+C_*,\qquad 0<r_*<1,                               \tag{14}
$$
and has compact sublevel sets in the lifted state space with $y>0$.

# Minorization and convergence

We give details because the middle action has no direct noise. In lifted coordinates $(Z_1,Z_3,\theta_1,\theta_3,w)$, $w=\log y$, every compact set admits a common minorization for any fixed positive time $t$, in particular $t_*$. Use local lifts of the two angular coordinates.

First the endpoint map at time $t$ depends continuously on the driving paths in the uniform norm near any continuously differentiable controlled trajectory, and is continuously differentiable in finite-dimensional Cameron–Martin shifts of those paths, with derivatives continuous in the paths and initial state. In fact the phase coefficient $a(w)=\sqrt\gamma g(e^w)$ has finite variation along each solution. Subtract $a(w)D_j$ from $\theta_j$ and the constant Brownian term from each vector $Z_j$. The transformed equations are ordinary integral equations with continuous input paths, containing the extra drift $-a'(w)\dot w D_j$ in the transformed phase, where $\dot w=-2h$. Local ordinary differential equation dependence gives the assertions since $a$ is $C^2$. The transformation agrees with the stochastic dynamics by integration by parts.

From every initial state we can reach the same target $(0,0,0,0,0)$ in these coordinates by continuously differentiable controls with surjective endpoint derivative. Prescribe smooth vector and angular paths and then recover the controls by subtracting drifts and dividing by the nonzero diffusion amplitudes. Take the initial vectors smoothly to zero, then adjust both phases with the vectors zero. Insert two disjoint smooth vector bumps in $Z_1$ alone with $\theta_1$ respectively $\pi/2$ and $-\pi/2$ on their supports. Return the phases to zero. The two changes in $w$ are opposite signed positive constants times the two squared bump amplitudes. Both amplitudes can be chosen strictly positive to obtain any required net change. Varying one amplitude gives a nonzero pure $w$ derivative. Additional smooth terminal variations of the vector and angular paths give all other terminal coordinate directions modulo this last one. Differentiating the recovered controls gives the desired finite collection of Cameron–Martin directions in driving-path space.

For completeness, take the finite-dimensional span of those directions and the reference driving path with the Cameron–Martin inner product $\int_0^t \dot u\cdot\dot v\,ds$. In an orthonormal basis the driving Brownian path is the sum of independent standard Gaussian coefficients times basis paths and an independent continuous centered Gaussian remainder, by orthogonal Gaussian projection. The remainder has positive probability in any uniform ball around zero. Indeed two independent copies have positive probability to lie in the same ball of a countable cover by sufficiently small balls, and their difference has the law of $\sqrt2$ times the remainder. Select a square invertible derivative minor among the Gaussian coordinates. Keeping other coordinates close to their reference values and the remainder close to zero, the inverse function theorem gives a common target ball covered by a bounded neighborhood of the selected coordinates, with Jacobian bounded above. This holds also for all initial points close to the reference point. Uniformity follows by keeping the derivative close to its central invertible matrix and the center image close to the target, or equivalently applying the local inverse theorem with parameters. Gaussian density on the bounded coordinate neighborhood is bounded below. Changing variables and integrating over the other coordinates and the remainder gives a positive Lebesgue lower bound on that target ball. A finite cover of the compact initial set and a smaller common ball prove the minorization. The use of zero vectors as target is legitimate in the lift.

Apply Hairer and Mattingly [2, Theorem 1.2] to the skeleton with drift (14) and the minorization on a sufficiently large compact sublevel. It has a unique invariant probability and geometric convergence in total variation with prefactor bounded by $C(1+W)$. The invariant law is stationary for all times since pushing it by any $P_s$ gives another invariant law for the skeleton. Contraction in total variation at intervening times gives (2). Starting at positive actions, the lifted laws at all times are supported there, so their total variation limit has the same property. Projection proves existence and (2) on the positive-action sector. Integrating pointwise convergence of bounded tests against any other invariant probability there proves uniqueness without a moment assumption. This completes the proof.

# References

[1] Z. Hani, Y. Li, A. Nahmod and G. Staffilani, [Non-equilibrium steady state for a three-mode energy cascade model](https://arxiv.org/abs/2505.16018v1), Eq. (1.8), Theorem 1 and Sections 4–6.

[2] M. Hairer and J. C. Mattingly, [Yet another look at Harris' ergodic theorem for Markov chains](https://arxiv.org/abs/0810.2777), Theorem 1.2.
