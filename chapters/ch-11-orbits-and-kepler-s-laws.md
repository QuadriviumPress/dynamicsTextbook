---
downloads:
  - file: ../exports/ch-11-orbits-and-kepler-s-laws.pdf
    title: Download chapter PDF
    static: true
---

(ch-11)=
# 11. Orbits and Kepler's Laws

[Summary](#sec-11-6) · [Practice Problems](#sec-11-7) · [Comparing orbital periods](#worked-11) · [Before you move on](#check-11)

```{admonition} How does doubling the semimajor axis change the orbital period around a fixed central mass?
:class: dropdown qp-review qp-chapter

Kepler’s third law gives a factor of the square root of eight, about 2.83.
```

<!-- Source PDF page 237; printed label 228. -->

::::{note} Learning Objectives

- Introduction to ellipses and elliptical orbits

- Introduction to Kepler’s Laws

- Application of Kepler’s laws to physics problems

- Discussion on orbital mechanics

::::

In this chapter, we will expand on orbits and their properties within a gravitational potential that was introduced in the last chapter. When one thinks of orbits, they likely picture the planets orbiting the Sun, the Moon orbiting the Earth, or communication satellites orbiting the Earth. The force behind orbits is gravity. As a reminder, gravity is a central force ([Chapter 10](#ch-10)) that follows an inverse-square law. The consequences of an inverse-square law central force are that bound orbits will be elliptical. In this chapter, we will look at elliptical orbits in more detail and how they apply to Kepler’s Laws.

::::{admonition} Examples of Orbits

Examples of circular orbits are geostationary satellites around the Earth.

Examples of elliptical orbits are the orbits of the planets around the Sun.

A good example of a [hyperbolic orbit](https://solarsystem.nasa.gov/asteroids-comets-and-meteors/comets/oumuamua/in-depth/) is the interstellar asteroid, ‘Oumuamua, which did a flyby of the Solar System in 2017.

::::

(sec-11-1)=
## 11.1 Definition of an Ellipse

[Figure 11.1](#fig-11-1) shows an example ellipse with several key properties labeled. An ellipse is essentially an elongated circle, where the longer of the two axes is the semi-major axis $(a)$ and the shorter of the two axes is the semi-minor axis $(b)$. The degree to which the circle has been stretched is called the eccentricity (or ellipticity) and is denoted by the symbol $\varepsilon$,

```{math}
:label: eq-11-1
:enumerator: 11.1

\varepsilon=\sqrt{1-\frac{b^2}{a^2}}.
```

[Figure 11.1](#fig-11-1) also shows two special points in red, which are called the foci (focus is the singular term). These two foci, denoted as $f_{1}$ and $f_{2}$, are located on the semi-major axis, each at a distance $\varepsilon a$ from the center of the ellipse. The foci of an ellipse define the shape. An ellipse is defined by a locus (path) of points where the total distance from any point on the locus to the two foci adds up to a constant. For example, [Figure 11.1](#fig-11-1) shows a point on the ellipse that is a distance $r_{1}$ from $f_{1}$ and a distance $r_{2}$ from $f_{2}$. The shape of the ellipse is defined such that the sum of those two distances $r_{1}+r_{2}$ = constant for every position on the locus. For an ellipse, $r_{1}+ r_{2}= 2a$.

<!-- Source PDF page 238; printed label 229. -->

:::{figure} ../images/figures/figure-11-1.png
:label: fig-11-1
:enumerator: 11.1
:alt: The major axis passes through both foci. A point on the ellipse is joined to each focus, and the angle at the right focus is marked.
:width: 351px

Schematic of an ellipse. The center is shown by a black dot and the two foci are shown as red dots. The semi-major axis $(a)$ and semi-minor axis $(b)$ are also labeled. The two foci are each a distance $\varepsilon a$ from the center, where $\varepsilon$ is the eccentricity. The distances from the two foci ($r_{1}$ and $r_{2}$) to any position on the ellipse sum to a constant, $r_{1}+ r_{2}$ = constant.
:::

The distances $r_{1}$ and $r_{2}$ in [Figure 11.1](#fig-11-1) can be measured relative to $a, \varepsilon$, and a position angle, $\theta$. [Figure 11.2](#fig-11-2) shows how we can relate these properties through Pythagoras’ theorem. Using the right-angle triangle in [Figure 11.2](#fig-11-2), we have

$$
r_{2}^{2}= (r_{1}\sin \theta)^{2}+ (2a\varepsilon + r_{1}\cos \theta)^{2}
$$

Expanding on this, we get

$$
\begin{aligned}
r_2^2&=r_1^2\sin^2\theta+4a^2\varepsilon^2+4a\varepsilon r_1\cos\theta+r_1^2\cos^2\theta\\
&=r_1^2(\sin^2\theta+\cos^2\theta)+4a\varepsilon(a\varepsilon+r_1\cos\theta).
\end{aligned}
$$

$$
r_{2}^{2}= r_{1}^{2}+ 4a\varepsilon (a\varepsilon + r_{1}\cos \theta)
$$

Finally, we can use the property that $r_{2}+ r_{1}= 2a$ for an ellipse.

$$
\begin{aligned}
(2a - r_{1})^{2}&= r_{1}^{2}+ 4a\varepsilon (a\varepsilon + r_{1}\cos \theta) \\
4a^{2}- 4ar_{1}+ r_{1}^{2}&= r_{1}^{2}+ 4a\varepsilon (a\varepsilon + r_{1}\cos \theta) \\
-4ar_{1}&= 4a\varepsilon (a\varepsilon + r_{1}\cos \theta) - 4a^{2}
\end{aligned}
$$

$$
r_{1}= -a\varepsilon ^{2}- r_{1}\varepsilon \cos \theta + a
$$

$$
r_{1}(1 + \varepsilon \cos \theta) = a(1 - \varepsilon ^{2})
$$

$$
r_{1}= \frac{a(1 - \varepsilon ^{2})}{1 + \varepsilon \cos \theta}
$$

<!-- Source PDF page 239; printed label 230. -->

:::{figure} ../images/figures/figure-11-2.png
:label: fig-11-2
:enumerator: 11.2
:alt: Figure shows the vector breakdown for a locus on an ellipse in terms of standard Cartesian coordinates.
:width: 351px

This shows the position vectors $r_{1}$ and $r_{2}$ again for the two foci, where $r_{1}$ has been broken up into two components, $r_{1}\sin \theta$ and $r_{1}\cos \theta$. This produces a right angle triangle with $r_{2}^{2} = (r_{1}\sin \theta)^{2}+ (2a\varepsilon + r_{1}\cos \theta)^{2}$ using the Pythagorean theorem.
:::

Now we don’t need to use the subscript for $r$. We can say that the distance to any point on the ellipse from a given focus is:

```{math}
:label: eq-11-2
:enumerator: 11.2

r = \frac{a(1 - \varepsilon ^{2})}{1 + \varepsilon \cos \theta}
```

::::{tip} Quick Questions

1. Find $r$ when $\theta = 0,90,180^{\circ}$. Hint, use the difference of squares to simplify.

2. For a locus point on the semi-minor axis, $r_{1}= r_{2}$. What angle, $\theta$, corresponds to this point? Express your answer in terms of $a,b,\varepsilon$.

3. Use the case where $r_1=r_2$ to prove that $\varepsilon=\sqrt{1-b^2/a^2}$ in [Equation 11.1](#eq-11-1).

::::

For our elliptical orbit, $r$ is the distance from one of the foci to the ellipse as a function of the angle. We define $\theta$ = 0 along the semi-major axis (e.g., see [Figure 11.1](#fig-11-1) for the definition of the angle). Since $-1 \le \cos \theta \le 1$, the distance from the focus is smallest when $\theta = 0^{\circ}$ and largest when $\theta = 180^{\circ}$.

[Figure 11.3](#fig-11-3) shows the definition of these closest and farthest points. This shortest distance from the focus is called the pericenter $(r_{p})$ and is shown in blue. The largest distance from the focus is called the apocenter $(r_{a})$ and it is shown in purple. The pericenter and apocenter distances are defined as:

```{math}
:label: eq-11-3
:enumerator: 11.3

r_{p}= a(1 - \varepsilon)
```

```{math}
:label: eq-11-4
:enumerator: 11.4

r_{a}= a(1 + \varepsilon)
```

<!-- Source PDF page 240; printed label 231. -->

:::{figure} ../images/figures/figure-11-3.png
:label: fig-11-3
:enumerator: 11.3
:alt: Figure shows an ellipse representing an orbit with the apocenter and pericenter distances and the semi-major and semi-minor axes labeled.
:width: 351px

The apocenter $r_{a}$ and pericenter $r_{p}$ for an ellipse. Also shown is $r_{c}$ the distance between the focus and locus at an angle that is perpendicular to the semi-major axis $(\theta = 90^{\circ})$.
:::

::::{admonition} Pericenter and Apocenter

For an elliptical orbit, the pericenter and apocenter are special places where $\dot{r}$ = 0. These are otherwise known as turning points. You are moving from a case of increasing radius (pericenter to apocenter) to a case of decreasing radius (apocenter to pericenter). So at these specific points, $\dot{r}$ is instantaneously zero.

If it helps, consider simple harmonic motion as an analogy. For a pendulum that is oscillating, the maximum amplitude $\theta _{\max}$ occurs when $K$ = 0. At that point, the system starts moving back in the opposite direction. So the maximum displacement is $\theta _{\max}$ when the kinetic energy is zero. For an elliptical orbit, the apocenter and pericenter are the equivalent of our turning points and they represent the maximum and minimum distances of the orbit.

::::

::::{tip} Quick Question

1. How do the apocenter and pericenter compare when $\varepsilon$ = 0? Does this make sense?

2. Hold the semimajor axis $a$ fixed. What happens to the apocenter and pericenter as $\varepsilon$ approaches 1 from below? What shape does the ellipse approach?

::::

In general, we use the term *perigee* for the pericenter and *apogee* for the apocenter when talking about orbits around the Earth, and *perihelion* and *aphelion* for the pericenter and apocenter of orbits around the Sun.

(sec-11-2)=
## 11.2 Ellipses as Orbits

The previous section defines the ellipse as a geometric shape. Now we will put some physics into the elliptical orbit so we can relate the motion of an object in a gravitational field.

<!-- Source PDF page 241; printed label 232. -->

Gravity is a central force that follows an inverse-square law. In [Chapter 10](#ch-10), we showed that the energy of a system under a central force has the form of

$$
E = \frac{1}{2} m\dot{r}^{2}+ U_{eff}
$$

where $U_{eff}$ is the effective potential. Since we are interested in orbits under gravity, we can define the effective potential as

$$
U_{eff}= \frac{1}{2} \frac{L^{2}}{mr^{2}} - \frac{\gamma}{r}
$$

where $L = mr^{2}\dot{\theta}$ is the angular momentum and $\gamma = GMm$. For central forces like gravity, $L$ = constant.

Starting from these equations, we must solve for $r(\theta)$ to describe the orbit. The full derivation of this solution is given in [Appendix B.1](#sec-B-1). It is a good exercise of your understanding if you can follow how we go from the two previous equations to the next equation.

Taking the equations for a central force, $r(\theta)$ is:

$$
r(\theta)=\left(\frac{L^2}{m\gamma}\right)
\frac{1}{1+\sqrt{1+\frac{2EL^2}{m\gamma^2}}\cos\theta}.
$$

For a bound orbit, this equation has the same form as the polar equation of an ellipse ([Equation 11.2](#eq-11-2)). The eccentricity is

```{math}
:label: eq-11-5
:enumerator: 11.5

\varepsilon=\sqrt{1+\frac{2EL^2}{m\gamma^2}}.
```

For a noncircular ellipse, $0<\varepsilon<1$, which requires $E_{\min}<E<0$ at fixed $L$. These are the same energy bounds that give two distinct positive turning radii in [Chapter 10.6](#sec-10-6).

In [Chapter 10.6](#sec-10-6), we showed that a circular orbit occurs when the energy of the system equals the local minimum of the effective potential. The radius of this circular orbit is

```{math}
:label: eq-11-6
:enumerator: 11.6

r_{c}= \frac{L^{2}}{m\gamma}
```

for the gravitational force. We can also prove this definition of $r_{c}$ using Newton’s laws for uniform circular motion.

$$
\begin{aligned}
\frac{\gamma}{r_{c}^{2}} &= \frac{mv^{2}}{r_{c}} \quad\Rightarrow  \gamma r_{c}= mv^{2}r_{c}^{2} \\
r_{c}&= \frac{(mvr_{c})^{2}}{m\gamma} \quad\Rightarrow  L = mvr_{c}
\end{aligned}
$$

$$
r_{c}= \frac{L^{2}}{m\gamma}
$$

<!-- Source PDF page 242; printed label 233. -->

So $r_{c}$ is the radius of a circular orbit with an angular momentum of $L = mvr_{c}$.

Combining [Equations 11.5](#eq-11-5) and 11.6 with the equation for $r(\theta)$, we can describe a position on the orbit as,

```{math}
:label: eq-11-7
:enumerator: 11.7

r(\theta) = \frac{r_{c}}{1 + \varepsilon \cos \theta}
```

::::{tip} Quick Questions

1. Find the relation between $r_{c}$ and $a$. Test this equation for $\varepsilon$ = 0. Does your answer make sense?

::::

There are different kinds of orbits. For $\varepsilon < 1$, the orbit is elliptical, with the special case of $\varepsilon$ = 0 for perfectly circular orbits. These are the only orbits we will deal with in great detail in this textbook.

For elliptical orbits, we define the pericenter and apocenter as the positions of closest and furthest distance from one of the foci. In terms of the physics of the system, we want to relate the pericenter and apocenter to $r_{c}$, because $r_{c}$ contains our physics.

$$
r = \frac{r_{c}}{1 + \varepsilon \cos \theta}
$$

The pericenter is the closest position and it corresponds to $\theta$ = 0 and the apocenter is the furthest position when $\theta = 180^{\circ}$. Putting these cases into $r$, we get:

```{math}
:label: eq-11-8
:enumerator: 11.8

r_{p}= \frac{r_{c}}{1 + \varepsilon}
```

```{math}
:label: eq-11-9
:enumerator: 11.9

r_{a}= \frac{r_{c}}{1 - \varepsilon}
```

For $\varepsilon \ge 1$, the orbit is unbound. These are hyperbolic orbits $(\varepsilon>1)$ or parabolic orbits $(\varepsilon=1)$. Holding $L$ fixed holds $r_c=L^2/(m\gamma)$ fixed. In this limit, as $\varepsilon$ approaches 1 from below, the apocenter distance $r_a=r_c/(1-\varepsilon)$ diverges and the orbit approaches a parabola.

::::{prf:example}
:label: example-11-1
:enumerator: 11-1

A satellite of mass $m$ orbits Earth in a circle of radius $r_0$. A brief engine burn gives it a radial velocity change $u$, with negligible change in position and mass during the burn. **a) How does the satellite's energy change? b) How does the new orbit depend on $|u|$?**

**Solution**


<!-- Source PDF page 243; printed label 234. -->

a) First, let’s consider the initial energy of the satellite. Since the satellite starts in a circular orbit, we know that $\dot{r}$ = 0 for the full orbit (radius does not change) and the system energy equals the minimum of the effective potential. From [Chapter 10.6](#sec-10-6), the radius and energy of a circular orbit are:

$$
r_{c}= \frac{L^{2}}{m\gamma}
$$

$$
E_{\min}= - \frac{1}{2} \frac{m\gamma ^{2}}{L^{2}}
$$

So our initial energy is $E_i=-m\gamma^2/(2L^2)$.

The radial impulse leaves the angular momentum $\vec L=\vec r\times\vec p$ unchanged, because $\vec r\times\Delta\vec p=0$. Both $L$ and $r_0$ are unchanged during the burn, so the effective potential has the same value immediately before and after it.

But, the energy boost does induce a change in the radial momentum, which means that $\dot{r} \neq 0$. If we have a radial velocity, then our energy after the boost, $E_{f}$ is

$$
E_{f}= \frac{1}{2} m\dot{r}^{2}+ U_{eff}
$$

Since the effective potential is unaltered by the engine boost, we can re-write $U_{eff}$ as $E_{i}$, since $E_{i}= U_{eff}$ before the engines fired.

$$
E_{f}= \frac{1}{2} m\dot{r}^{2}+ E_{i}
$$

Immediately after the burn, $\dot r=u$, so the energy increases by $mu^2/2$ for an inward or outward impulse.

b) [Figure 11.4](#fig-11-4) shows the case of a burn that leaves the satellite bound to Earth.

<!-- Source PDF page 244; printed label 235. -->

:::{figure} ../images/figures/figure-11-4.png
:label: fig-11-4
:enumerator: 11.4
:alt: Figure shows an effective energy graph for the orbit with two different energies following the maneuver.
:width: 248px

Change in energy for a radial impulse that leaves the satellite bound. The initial circular orbit has energy $E_i$ at the minimum of the effective potential. The final energy $E_f$ lies above the minimum and below zero.
:::

In the bound case, the energy line meets the effective potential curve at two radii, $r_1$ and $r_2$. These are the perigee and apogee of the new ellipse. An inward impulse initially sends the satellite toward perigee.

In general, let $v_c=\sqrt{GM/r_0}$ be the initial circular speed, where $M$ is Earth's mass. Then $L=mr_0v_c$ and $E_i=-mv_c^2/2$. Substituting $E_f=E_i+mu^2/2$ into [Equation 11.5](#eq-11-5) gives

$$
\varepsilon=\frac{|u|}{v_c}.
$$

The orbit is circular for $u=0$, elliptical for $0<|u|<v_c$, parabolic for $|u|=v_c$, and hyperbolic for $|u|>v_c$.

::::

(sec-11-3)=
## 11.3 Kepler’s Laws

Kepler introduced three laws to describe planetary motion. These were based on careful observations by astronomer Tycho Brahe. Kepler used the systematics of these observations to determine how planets move. About 80 years later, Newton was able to explain this planetary motion using the physics of gravity.

The three laws of planetary motion are:

1. Planets move on elliptical orbits with the Sun at one focus.

2. The vector from the Sun to a planet sweeps out equal areas in equal times.

3. The square of the period of a full orbit about the Sun is proportional to the cube of the semi-major axis.

For the first law, we have shown in this chapter (and in the last chapter) that bound orbits are elliptical in a gravitational potential (we consider circular orbits to be a special case of the elliptical orbit where $r_{p}= r_{a}$). Gravity being a central force that follows an inverse-square law will naturally give rise to elliptical orbits provided that the system is bound.

<!-- Source PDF page 245; printed label 236. -->

::::{tip} Quick Question

1. The first law states that the planets have elliptical orbits with the Sun at one focus. But an ellipse by definition has two foci. What is at the other focus for planetary orbits?

::::

For the second law, the radius vector from the Sun sweeps equal areas in equal times because of the conservation of angular momentum. Recall also that for a central force, all motion takes place in a 2-D plane (see [Chapter 10](#ch-10)). Thus, we can use plane polar coordinates to describe the motion alone. [Figure 11.5](#fig-11-5) shows the area swept out by the radius vector in time $\Delta t$ in polar coordinates.

:::{figure} ../images/figures/figure-11-5.png
:label: fig-11-5
:enumerator: 11.5
:alt: Figure shows a standard set of 3d Cartesian axes with a vector sweeping out an area between two points.
:width: 195px

Motion in the $xy$ plane from a central force. In time $\Delta t$, the object moves from position $a$ to position $b$ and sweeps out an area defined by the triangle from the origin to $a$ and $b$.
:::

In time $\Delta t$, a particle moves from position $a$ to position $b$ as shown in [Figure 11.5](#fig-11-5). The area (from the origin) to those points is a triangle with

$$
\begin{aligned}
\Delta A &= \frac{1}{2} r(r\Delta \theta) = \frac{r^{2}\Delta \theta}{2} \\
\frac{\Delta A}{\Delta t} &= \frac{r^{2}}{2} \frac{\Delta \theta}{\Delta t} \quad\Rightarrow  \text{divide both sides by}\Delta t
\end{aligned}
$$

Note that this assumes that you have small enough angles $\Delta \theta$ so that we can approximate the area as a triangle. This approximation is true for infinitesimally small times. Therefore, we can assume $\Delta t \rightarrow$ $\mathrm{d}t, \Delta A \rightarrow$ $\mathrm{d}A$, and $\Delta \theta \rightarrow$ $\mathrm{d}\theta$.

$$
\begin{aligned}
\frac{\mathrm{d}A}{\mathrm{d}t} &= \frac{r^{2}}{2} \frac{\mathrm{d}\theta}{\mathrm{d}t} \\
\dot{A} &= \frac{r^{2}\dot{\theta}}{2} \quad\Rightarrow  \text{recall} L = mr^{2}\dot{\theta} \\
\dot{A} &= \frac{L}{2m} \quad\Rightarrow  L = \mathrm{constant} \\
\dot{A} &= \mathrm{constant}
\end{aligned}
$$

Because we have a constant angular momentum, we naturally get Kepler’s second law that equal areas are swept out in equal time intervals (or $\dot{A}$ = constant).

<!-- Source PDF page 246; printed label 237. -->

For the third law, we have:

```{math}
:label: eq-11-10
:enumerator: 11.10

\frac{T^{2}}{a^{3}} = \mathrm{constant}
```

where $T$ is the period and $a$ is the semi-major axis. To show this is the case, we need to use the previous laws and our equations for the properties of an ellipse.

From the second law, $\dot{A}$ is a constant. So we know the speed by which we trace out an area in our ellipse. The total area of an ellipse is just $A_{tot}= \pi ab$, where $a$ and $b$ are the semi-major and semi-minor axes. Thus, the period can be given as:

$$
T = \frac{A}{\dot{A}} = \frac{\pi ab}{L/2m} = \frac{2\pi mab}{L}
$$

We also can relate the semi-major and semi-minor axes to each other: $b=a\sqrt{1-\varepsilon^2}$. Now we need to get $1-\varepsilon^2$ in terms of $a$ and the physics. From Equations (11.8) and (11.9)

$$
\begin{aligned}
r_{p}&= \frac{r_{c}}{1 + \varepsilon} \\
r_{a}&= \frac{r_{c}}{1 - \varepsilon}
\end{aligned}
$$

We also know that $r_{p}+ r_{a}= 2a$ for an ellipse. Therefore, we can add the above equations to give:

$$
\begin{aligned}
r_{p}+ r_{a}&= 2a \\
2a &= \frac{r_{c}}{1 + \varepsilon} + \frac{r_{c}}{1 - \varepsilon} \\
2a &= r_{c}\bigg(\frac{1 - \varepsilon}{1 - \varepsilon ^{2}} + \frac{1 + \varepsilon}{1 - \varepsilon ^{2}} \bigg) \\
2a &= r_{c}\bigg(\frac{2}{1 - \varepsilon ^{2}} \bigg) \\
1 - \varepsilon ^{2}&= \frac{r_{c}}{a}
\end{aligned}
$$

Using $r_{c}= L^{2}/(m\gamma)$,

$$
1 - \varepsilon ^{2}= \frac{L^{2}}{am\gamma}
$$

<!-- Source PDF page 247; printed label 238. -->

Thus, we can re-write the period equation as:

$$
\begin{aligned}
T&=\frac{2\pi mab}{L}\\
&=\frac{2\pi ma^2\sqrt{1-\varepsilon^2}}{L}\\
&=\frac{2\pi ma^2\sqrt{L^2/(am\gamma)}}{L},\\
T^2&=\frac{4\pi^2m^2a^4(L^2/(am\gamma))}{L^2}
=\frac{4\pi^2ma^3}{\gamma}.
\end{aligned}
$$

$$
T^{2}= \frac{4\pi ^{2}a^{3}}{GM} \quad\Rightarrow  \text{sub} \gamma = GMm
$$

```{math}
:label: eq-11-11
:enumerator: 11.11

\frac{T^{2}}{a^{3}} = \frac{4\pi ^{2}}{GM} = \mathrm{constant}
```

(sec-11-4)=
## 11.4 Application of Kepler’s Laws

Here we will look at a few problems that apply Kepler’s Laws.

::::{prf:example}
:label: example-11-2
:enumerator: 11-2

Halley’s comet has a period of 75 years. **What is its semi-major axis in au?** The unit of “au” is the “Astronomical Unit” and represents the distance between the Earth and the Sun (roughly 150 million km).

**Solution**

This question is a straightforward example of Kepler’s third law. We will solve it in two ways. The first way is to just apply Kepler’s third law as it is written.

$$
T^{2}= \frac{4\pi ^{2}a^{3}}{GM}
$$

Note for comets, the orbit is around the Sun (the Sun is at one focus). So we need to set $M = M_{sun}= 2.0 \times 10^{30}$ kg. Plugging in our numbers, we get:

<!-- Source PDF page 248; printed label 239. -->

$$
[75\,\mathrm{years} \times (3.154 \times 10^{7}\,\mathrm{s/year})]^{2}
= \frac{4\pi^{2}a^{3}}{(6.67\times10^{-11}\,\mathrm{m^{3}\,kg^{-1}\,s^{-2}})(2.0\times10^{30}\,\mathrm{kg})}.
$$

$$
5.6 \times 10^{18}\mathrm{s}^{2}= (2.97 \times 10^{-19}\mathrm{s}^{2}\mathrm{m}^{-3})a^{3}
$$

$$
a^{3}= 1.9 \times 10^{40}\mathrm{m}^{3}
$$

$$
a = 2.66 \times 10^{12}\mathrm{m}
$$

$$
a = 18 \mathrm{au}
$$

Now this is a perfectly acceptable way to solve the problem, but it involves a lot of math and plugging big numbers into a calculator. It is easy to make a mistake with that. A better way to solve this problem is to use scaling relations.

From the third law, $T^2\propto a^3$, or $T^2/a^3=$ constant. That means if we know $T$ and $a$ for one orbit, we can scale that solution to correspond to any other orbit around the same object. Consider two objects orbiting the Sun. The first object has a period $T_1$ and a semi-major axis $a_1$; the second object has a period $T_2$ and semi-major axis $a_2$. Since

$$
T^{2}\propto a^{3},
$$

$$
\bigg(\frac{T_{1}}{T_{2}} \bigg)^{2}= \bigg(\frac{a_{1}}{a_{2}} \bigg)^{3}
$$

This is a *scaling relation*. It is a much simpler (and faster) way to solve the same problem. As long as you have a reference system, you can scale that reference system to any other orbit that goes around the same body. A convenient reference system is the Earth. We know that it takes 1 year for the Earth to orbit the Sun and the Earth by definition is 1 au from the Sun. So our scaling relation becomes:

$$
\Bigg(\frac{T}{1 \mathrm{year}} \Bigg)^{2}= \bigg(\frac{a}{1 \mathrm{au}} \bigg)^{3}
$$

With this scaling relation, let’s go back to our question about Halley’s comet. Halley’s comet has a period of 75 years.

$$
\begin{aligned}
\Bigg(\frac{75 \mathrm{years}}{1 \mathrm{year}} \Bigg)^{2}&= \bigg(\frac{a}{1 \mathrm{au}} \bigg)^{3} \\
\bigg(\frac{a}{1 \mathrm{au}} \bigg) &= 75^{2/3} \\
a &= 18 \mathrm{au}
\end{aligned}
$$

Look at how much faster it was to solve the same problem using a scaling relation. You get the same answer, but the math is much simpler. You can also make quick comparisons between systems using scaling relations, which makes these approaches to solving problems very efficient.

<!-- Source PDF page 249; printed label 240. -->


Note, the above scaling relation only applies to orbits around the Sun. If you change the source of the gravitational field, you need to change your reference orbit. This is because the constant of proportionality between $T^{2}$ and $a^{3}$ depends on the mass, $M$, that is producing the gravitational field.

Scaling relations, like the one used in this question, can be extremely useful. In the astrophysics field, scaling relations are often used to describe trends observed between physical properties such as size, luminosity, mass, and color of stars and galaxies. It can be very hard to determine these properties due to the large distances, gas clouds, and other factors in space. So, scaling relations such as the Faber-Jackson Relation (FJR) are used to determine these physical properties that are otherwise difficult to obtain or compare.

::::

::::{prf:example}
:label: example-11-3
:enumerator: 11-3

Halley’s comet has an eccentricity of $\varepsilon = 0.967$. **What are the perihelion and aphelion distances and how fast is the comet traveling at those positions?**

**Solution**

Perihelion and aphelion are the terms used for the pericenter and apocenter when the Sun is at the focus. From Equations (11.3) and (11.4) and the semi-major axis of 18 au for Halley’s comet from the last problem, we can easily solve for $r_{p}$ and $r_{a}$.

$$
r_{p}= a(1 - \varepsilon) = (18 \mathrm{au})(1- 0.967) = 0.6 \mathrm{au}
$$

$$
r_{a}= a(1 + \varepsilon) = (18 \mathrm{au})(1 + 0.967) = 35 \mathrm{au}
$$

To get the speeds at perihelion and aphelion, let’s start with the angular momentum. At these positions, the radial vectors and velocity vectors are perpendicular $(\dot{r}$ is zero). Thus,

$$
L = mv_{a}r_{a}= mv_{p}r_{p}
$$

which is a constant. We can also relate $L$ to the equivalent radius for a circular orbit, $r_{c}$, and we can relate $r_{c}$ to the perihelion and aphelion distances.

<!-- Source PDF page 250; printed label 241. -->

$$
\begin{aligned}
r_{c}&= \frac{L^{2}}{m\gamma} \\
r_{p}&= \frac{r_{c}}{1 + \varepsilon} \\
r_{a}&= \frac{r_{c}}{1 - \varepsilon}
\end{aligned}
$$

Plugging these in with the angular momentum equation,

$$
\begin{aligned}
mv_pr_p&=\sqrt{r_cm\gamma}=\sqrt{(1+\varepsilon)r_pm\gamma},\\
v_p&=\sqrt{\frac{(1+\varepsilon)\gamma}{r_pm}}
=\sqrt{\frac{GM(1+\varepsilon)}{r_p}}.
\end{aligned}
$$

Follow the same procedure for the aphelion distance to get

$$
v_a=\sqrt{\frac{GM(1-\varepsilon)}{r_a}}.
$$

Since we are interested in speeds, we do not care about the negative signs with the square root.

If we plug in our values for $M, \varepsilon, r_{a}$ and $r_{p}$ into the above equations, we get:

$$
v_{p}= 55 \text{km s}^{-1}
$$

$$
v_{a}= 0.9 \text{km s}^{-1}
$$

As expected, we get $v_{p}> v_{a}$.

1. Prove that $v_a=\sqrt{GM(1-\varepsilon)/r_a}$.

2. Show that $v_{p}$ = 55 km $\mathrm{s}^{-1}$ and $v_{a}= 0.9$ km $\mathrm{s}^{-1}$ for Halley’s comet.

::::

<!-- Source PDF page 251; printed label 242. -->

(sec-11-5)=
## 11.5 Real World Application

Preventing an asteroid strike on Earth may seem like a plot out of a movie, but there is ongoing research into how to do this properly. Rather than trying to blow up the asteroid, scientists have come up with a different technique: alter the orbit through a kinetic impact. The basis of this plan is to slam a spacecraft into an asteroid head-on so that it loses angular momentum and subsequently moves into a slightly different orbit.

The Double Asteroid Redirection Test (DART) spacecraft was launched to test this exact scenario. DART targeted a tiny asteroid called Dimorphos, which is in orbit around a larger asteroid, Didymos. The goal of this mission was to use the kinetic impact of DART to change the orbital parameters of Dimorphos.

On 26 September 2022, DART made impact on Dimorphos and successfully caused the moonlet to spiral inward into a new (smaller) orbit. Subsequent observations confirmed a new orbital period that decreased by 32 minutes (from an original length of almost 12 hours). The mission was a big success and showed that such techniques could be used to protect the Earth in future.

For more information: [The DART Mission Website](https://dart.jhuapl.edu/Mission/index.php) has lots of information and there is also [video of the impact](https://www.youtube.com/watch?v=dkr33IjUnqQ). NASA's [Planetary Defense page on DART](https://www.nasa.gov/planetarydefense/dart) covers the science and engineering behind the mission.

(sec-11-6)=
## 11.6 Summary

::::{important} Key Takeaways

This chapter expands on orbits from [Chapter 10](#ch-10), describing and defining the geometric shapes and physics of elliptical orbits. Ellipses are elongated circles of semi-major axis $a$, semi-minor axis $b$, and eccentricity $\varepsilon$. Mathematically, these shapes are defined as:

$$
r = \frac{a(1 - \varepsilon ^{2})}{1 + \varepsilon \cos \theta}
$$

$$
\varepsilon=\sqrt{1-\frac{b^2}{a^2}}.
$$

where $r$ is measured from one of the two foci of the ellipse. The closest point of an ellipse to the focus is called the pericenter and the furthest point is called the apocenter:

$$
r_{p}= a(1 - \varepsilon)
$$

$$
r_{a}= a(1 + \varepsilon)
$$

For a system with only gravity acting, we derived the orbit equation in terms of the

<!-- Source PDF page 252; printed label 243. -->

angular momentum $L$ and total energy $E$,

$$
r = \frac{L^{2}/(m\gamma)}{1 + \varepsilon \cos \theta}
$$

$$
\varepsilon=\sqrt{1+\frac{2EL^2}{m\gamma^2}}.
$$

and we defined a radius, $r_{c}$, which represents the radius of a circular orbit for a system of angular momentum $L$ and $E = E_{\min}$.

$$
r_{c}= \frac{L^{2}}{m\gamma}
$$

Note that $E \ge U_{eff}$ for a gravitational field, because gravity is a central force. Thus, a key element to the shape of an orbit is the amount of energy in the system. If there is the minimum energy, the orbit is circular. As the energy increases, the orbit becomes elliptical and then unbound (parabolic or hyperbolic).

This chapter also discusses Kepler’s three laws of planetary motion. These laws apply to orbits because gravity is a central force with an inverse-square law. The most applicable law is the third law, where

$$
\frac{T^{2}}{a^{3}} = \frac{4\pi ^{2}}{GM} = \mathrm{constant}
$$

A useful technique when applying Kepler’s third law is to use scaling relations. If you know a solution for one case of $T$ and $a$, you can scale to any other case of $T$ or $a$ for the same gravitational field.

::::

<!-- Source PDF page 253; printed label 244. -->

::::{important} Important Equations

**Eccentricity:**

$$
\varepsilon = \sqrt{1 - \frac{b^{2}}{a^{2}}} = \sqrt{1 + \frac{2EL^{2}}{m\gamma ^{2}}}
$$

**Pericenter:**

$$
r_{p}= a(1 - \varepsilon) = \frac{r_{c}}{1 + \varepsilon},\qquad
v_{p}= \sqrt{\frac{GM(1 + \varepsilon)}{r_{p}}}
$$

**Apocenter:**

$$
r_{a}= a(1 + \varepsilon) = \frac{r_{c}}{1 - \varepsilon},\qquad
v_{a}= \sqrt{\frac{GM(1 - \varepsilon)}{r_{a}}}
$$

**Distance:**

$$
r = \frac{a(1 - \varepsilon ^{2})}{1 + \varepsilon \cos \theta} = \frac{r_{c}}{1 + \varepsilon \cos \theta},\qquad
r_{c}= \frac{L^{2}}{m\gamma}
$$

**Kepler’s 3rd Law:**

$$
\frac{T^{2}}{a^{3}} = \frac{4\pi ^{2}}{GM} = \mathrm{constant}
$$

::::

<!-- Source PDF page 254; printed label 245. -->

(sec-11-7)=
## 11.7 Practice Problems

See [Appendix C](#app-c) for answers to the practice problems.

::::{exercise}
:label: problem-11-1
:enumerator: 11-1

Find the eccentricities of the orbits of the following Solar System objects, given their aphelion and perihelion distances.

a) Mercury: aphelion = 0.4667 au, perihelion = 0.3075 au

b) Ceres: aphelion = 2.98 au, perihelion = 2.55 au

c) Halley’s comet: aphelion = 35.14 au, perihelion = 0.59278 au

d) Quaoar: aphelion = 45.488 au, perihelion = 41.900 au

[Solution in Appendix C](#solution-11-1)

::::

::::{exercise}
:label: problem-11-2
:enumerator: 11-2

Find the orbital periods for the Solar System objects in [Problem 11-1](#problem-11-1).

[Solution in Appendix C](#solution-11-2)

::::

::::{exercise}
:label: problem-11-3
:enumerator: 11-3

How much faster is Mercury at perihelion than aphelion? Use the values given in [Problem 11-1](#problem-11-1).

[Solution in Appendix C](#solution-11-3)

::::

::::{exercise}
:label: problem-11-4
:enumerator: 11-4

Two planets $(A$ and $B)$ orbit the same star. Planet $A$ has an orbital period of 45 years and Planet $B$ has a period of 100 years. With careful observations, the semi-major axis of Planet $B$ is found to be 26.5 au. What is the semi-major axis of Planet $A$?

[Solution in Appendix C](#solution-11-4)

::::

::::{exercise}
:label: problem-11-5
:enumerator: 11-5

A rogue asteroid collides with Saturn’s moon Mimas and knocks Mimas into a new orbit that is exactly twice its old period of $22.5^{h}$. Knowing its previous semi-major axis was $1.855 \times 10^{5}$ km, find the semi-major axis of its new orbit.

[Solution in Appendix C](#solution-11-5)

::::

<!-- Source PDF page 255; printed label 246. -->

::::{exercise}
:label: problem-11-6
:enumerator: 11-6

Tau Ceti is a star approximately 11.9 light years from Earth and is known to have a planetary system. One of its planets, Tau Ceti-e, has an orbit with a semi-major axis $\approx 0.538$ au and period $\approx 162.9$ days. Use this information to estimate the mass of Tau Ceti.

[Solution in Appendix C](#solution-11-6)

::::

::::{exercise}
:label: problem-11-7
:enumerator: 11-7

What is the speed of a satellite in circular orbit around the Earth with a radius of orbit of $R_{s}$?

[Solution in Appendix C](#solution-11-7)

::::

::::{exercise}
:label: problem-11-8
:enumerator: 11-8

A star orbits the central black hole of a galaxy in an elliptical orbit with $a$ = 650 au. If the star takes 15 years to complete one orbit, what is the mass of the central black hole relative to the Sun’s mass?

[Solution in Appendix C](#solution-11-8)

::::

::::{exercise}
:label: problem-11-9
:enumerator: 11-9

A satellite is orbiting the Earth in an elliptical orbit. If the eccentricity is $\varepsilon = 0.4$ and its speed at apogee is $v_{0}$, what is the speed at perigee?

[Solution in Appendix C](#solution-11-9)

::::

::::{exercise}
:label: problem-11-10
:enumerator: 11-10

A satellite has an elliptical orbit where it is 250km above the Earth’s surface at perigee and it is traveling at a speed of 8km $\mathrm{s}^{-1}$ at perigee. How high above the Earth’s surface is this satellite at apogee? Hint: You can assume the Earth’s radius is 6370km and the mass of the Earth is $5.97 \times 10^{24}\mathrm{kg}$.

[Solution in Appendix C](#solution-11-10)

::::

<!-- Source PDF page 256; printed label 247. -->

::::{exercise}
:label: problem-11-11
:enumerator: 11-11

A comet orbits the Sun with eccentricity $\varepsilon$ and perihelion distance $p$. Assume Earth has a circular orbit of radius $R$ in the same plane and that $0<p<R$.

a) Find the comet’s distance from the Sun in terms of $p$, $\varepsilon$, and the angle $\theta$ measured from perihelion.

b) For an ellipse with $0<\varepsilon<1$, when are there two crossings of Earth's orbit? Find their angles. When are the orbits tangent?

c) What happens if $\varepsilon$ = 0?

d) What happens if $\varepsilon$ = 1?

[Solution in Appendix C](#solution-11-11)

::::

(worked-11)=
## Comparing orbital periods

**Quick reference** — For negligible satellite masses around the same central body, $T^2$ scales as $a^3$, where $a$ is the semimajor axis.

```{admonition} Worked example
**Problem** — One orbit has four times the semimajor axis of another. What is the period ratio?

**Strategy** — Divide the two forms of Kepler’s third law.

**Solution** — The squared ratio is $4^3=64$, so the period ratio is 8.

**Check** — Squaring 8 recovers 64. The larger orbit takes longer.
```

```{warning} Common mistake
Use distances from the center of the attracting body. Altitudes above its surface give a different ratio.
```

**Explore further** — See [circular and elliptical orbits](https://quadriviumpress.com/principlesOfMechanics/ch-09-central-force-motion/) in *Principles of Mechanics*.

(check-11)=
## Before you move on

Compare the speed of a planet at the two ends of its orbit’s major axis.

Next · [12. The Lagrange Method](ch-12-the-lagrange-method.md)
