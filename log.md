# Work log and independent checks

26 December 2026 UTC. The public card described the problem as open. We checked the original equations, the polynomial rate and boundary analysis in Hani et al. and checked the two hypotheses of the Harris theorem used here. The repository search by problem number in titles returned no previous submission.

## Auxiliary circle diffusion

There is a second argument for the crucial positive drift at all positive damping strengths. With $D=\gamma/2$ and $V(\theta)=\theta+2\sin\theta$, the positive periodic function
$$
 p(\theta)=\int_0^{2\pi}\exp(-(V(\theta+s)-V(\theta))/D)\,ds
$$
solves $Dp'-V'p=e^{-2\pi/D}-1$ by differentiating the integral after translation. This is the stationary flux equation. At each $0<s<2\pi$ set $b=\sin(s/2)>0$ and $u=\theta+s/2$. The angular weight in the integral is proportional to $e^{-4b\cos u/D}$. The average of $\sin u$ is zero, and the average of $\cos u$ is strictly negative by pairing $u$ with $u+\pi$. Thus the mean of $\sin\theta$ is strictly positive. This uses the full angular drift including its constant part. The code evaluates the same integrals with modified Bessel functions at five damping strengths and checks a finite integration horizon for the Jensen estimate. The sign is established by the analytic argument.

A potential pitfall at strong damping would be to demand that the sine mean exceed the damping. That is impossible for $\gamma\ge1$. The finite-time average of the forced endpoint is sufficient. If $0<m<\gamma$, then $\gamma T\int_0^\infty e^{2(m-\gamma)s}ds=\gamma T/[2(\gamma-m)]>T/2$. Equality $m=\gamma$ gives growth linear in the integration horizon. If $m>\gamma$ the integral grows exponentially. The logarithmic radial cutoff of the corrector allows the coefficients in the finite-time bounds to be arbitrarily large but fixed.

## Boundary and radial checks

The exponent of the endpoint reference measure follows independently from the one-dimensional zero-flux equation
$$
 (T-x^3)p=(T/4)(xp)' .
$$
It gives $p(x)\propto x^3e^{-4x^3/(3T)}$, the image under $x=|Z|^2$ of the eight-dimensional radial reference law used in the paper. This checks the dimension and excludes an additional boundary term at zero. The phase law need not decouple from the endpoint actions. The joint entropy calculation uses the actual angular drift divergence $2h$ and yields a nonzero entropy loss even at equal temperatures. Reversing its sign would reverse the claimed repulsion from zero middle action.

The script independently applies the eight Cartesian derivatives to two powers of the radius squared, checks the reversible gradient, the reciprocal-action drift and both signs of angular divergence, then tests the high-energy change of variables using 20 polynomial jets. It detects five incorrect coefficient choices. The sample angular integrations are numerical controls. They give no validated values of the final mixing rate.

## Compactness and mixing checks

* In the capped process the bounded function of $X$ has derivative asymptotic to $X^{-3/2}/2$. Multiplication by the cubic drift controls a superlinear power of $X$, so the time averages of $h$ are uniformly integrable even if initial endpoint actions diverge. The contradiction proof uses the same fixed time for the inverse-power drift and the Harris skeleton.
* Initial actions with $y$ small and $X$ simultaneously large are covered by two separate bounds. On paths reaching $y=1$ one only pays a smaller exponential in $H$ via the true dynamics. This term is absorbed after picking its exponent strictly below that in the high-energy estimate.
* The lifted state has 18 directly forced coordinates and one unforced logarithmic coordinate. A nonzero controlled bump amplitude gives a derivative in the last coordinate while preserving all other terminal coordinates. The proof uses ordinary integral equations after a finite-variation integration by parts, so it needs only the specified twice continuously differentiable phase-noise coefficient. A minorization valid at every fixed positive time allows the drift time to be chosen before the minorization.
* The original process has no invariant boundary component in the positive sector. The lift includes zero endpoint vectors only to obtain compact sets. An initial positive radial pair stays positive at every finite time, and total variation passes this property to the stationary limit. No convergence statement from a vanishing middle action is made.
