---
downloads:
  - file: ../exports/ch-10-central-forces-and-motion-in-space.pdf
    title: Download chapter PDF
    static: true
---

(ch-10)=
# 10. Central Forces and Motion in Space

[Summary](#sec-10-8) · [Practice Problems](#sec-10-9) · [Before you move on](#check-10)

```{admonition} Why does motion in a central force stay in a plane for nonzero angular momentum?
:class: dropdown qp-review qp-chapter

Zero torque preserves the angular momentum vector. The position remains perpendicular to it.
```

<!-- Source PDF page 216; printed label 207. -->

::::{note} Learning Objectives

- Introduction to central forces

- Description of motion in space

- Effective potential of central forces

- Revisiting gravity as a central force

::::

In this chapter, we will expand on a few concepts that have already been covered. We will discuss central forces and their application. We will also expand on the motion of objects in 3-D under central forces and apply the concepts of central forces to gravity.

(sec-10-1)=
## 10.1 Introduction to Central Forces

Consider a particle of fixed mass at a position that can be defined by the vector $\vec{r}$ with respect to an origin. We’ll also define $\hat{r}$ as the unit vector in the direction of $\vec{r}$. Recall that a unit vector has a length of one such that $\hat{r} \cdot \hat{r}$ = 1 and $\vec{r} = r\hat{r}$.

:::{figure} ../images/figures/figure-10-1.png
:label: fig-10-1
:enumerator: 10.1
:alt: Figure shows the point P in standard 3D Cartesian coordinates.
:width: 168px

Point $P$ is the particle. Shown in red is the vector $\vec{r}$. $\hat{r}$ is shown in black as the unit vector in the direction of $\vec{r}$.
:::

A *central force* is defined as follows:

1. The force is directed toward or away from the origin (e.g., the force acts along $\hat{r}$ )

2. The magnitude of the force depends only on the distance $r$.

```{math}
:label: eq-10-1
:enumerator: 10.1

\vec{F} = f(r)\hat{r} = f(r) \frac{\vec{r}}{r}
```

A central force is *attractive* if $f(r) < 0$ (the force points toward the origin) and repulsive if $f(r) > 0$ (the force points away from the origin). An attractive force acts to bring the particle to the origin, whereas a repulsive force acts to move the particle away from the origin. We have already discussed several such central forces in previous chapters.

<!-- Source PDF page 217; printed label 208. -->

**Examples of central forces:**

Gravity: $\vec{F}=-\dfrac{GMm}{r^2}\hat{r}$

Electrostatic force: $\vec{F}=\dfrac{kQq}{r^2}\hat{r}$

Spring Force: $\vec{F} = -kr\hat{r}$ $\Rightarrow$ often written in terms of 1-D motion (e.g., $F = -kx$)

Note that gravity and the spring force are always attractive $(f(r) < 0)$. The electrostatic force can be either attractive or repulsive (depends on the charges).

(sec-10-2)=
## 10.2 Properties of Central Forces

(sec-10-2-1)=
### 10.2.1 Central Forces are Conservative Forces

Central forces are all *conservative forces*. In [Chapter 8](#ch-8), we discussed conservative forces and showed that conservative forces obey,

$$
\vec{\nabla} \times \vec{F} = 0
$$

If a central force is defined as $\vec{F} = f(r)\hat{r}$, then we can show that $\vec{\nabla} \times \vec{F}$ = 0 for all central forces. For simplicity, we will use spherical coordinates for the curl (see [Appendix A.5](#sec-A-5)).

$$
\begin{aligned}
\vec{\nabla} \times \vec{F}
&= \frac{1}{r^{2}\sin \theta}
\begin{vmatrix}
\hat{r} & r\hat{\theta} & r\sin\theta\,\hat{\varphi} \\
\dfrac{\partial}{\partial r} & \dfrac{\partial}{\partial \theta} & \dfrac{\partial}{\partial \varphi} \\
f(r) & 0 & 0
\end{vmatrix} \\
&= \frac{1}{r^{2}\sin \theta}(0 - 0)\hat{r}
+ \frac{1}{r\sin \theta}\left(\frac{\partial f(r)}{\partial \varphi} - 0\right)\hat{\theta}
+ \frac{1}{r}\left(0 - \frac{\partial f(r)}{\partial \theta}\right)\hat{\varphi} \\
&= 0
\end{aligned}
$$

Because $f(r)$ does not depend on $\theta$ or $\varphi$ (by definition), the partial derivatives of $f(r)$ with respect to $\theta$ and $\varphi$ equal zero and the curl of $\vec{F}$ is zero. This means a general central force will always be conservative. Note that a conservative force may not be central. The force must still obey the two criteria in the first section to be defined as a central force.

If a central force is conservative, that means there is a potential field $U(r)$ that can describe the force where,

$$
U = -\int f(r)\mathrm{d}r
$$

<!-- Source PDF page 218; printed label 209. -->

where $\mathrm{d}r$ is a tiny displacement along the path. Recall that for conservative fields, the change in potential energy is independent of the path. Only the initial and final points matter.

Or we can solve for the force if we know the potential of the central force:

```{math}
:label: eq-10-2
:enumerator: 10.2

\vec{F} = -\vec{\nabla}U = - \frac{\partial U}{\partial r} \hat{r}
```

since the force is radial, only the radial component of the gradient matters. For a review of the properties of conservative forces, see [Chapter 8](#ch-8).

(sec-10-2-2)=
### 10.2.2 Angular Momentum is Conserved

Another feature of central forces is that angular momentum is conserved. The angular momentum for a particle is defined as:

$$
\vec{L} = \vec{r} \times \vec{p}
$$

where $\vec{r}$ is the radial vector from the origin to the particle and $\vec{p} = m\vec{v}$ is the momentum of that particle. If the mass of the particle is constant, the time derivative of the angular momentum is then:

$$
\begin{aligned}
\frac{\mathrm{d}\vec{L}}{\mathrm{d}t} &= \frac{\mathrm{d}}{\mathrm{d}t} (\vec{r} \times \vec{p}) \\
&= \frac{\mathrm{d}\vec{r}}{\mathrm{d}t} \times \vec{p} + \vec{r} \times \frac{\mathrm{d}\vec{p}}{\mathrm{d}t} \\
&= \vec{v} \times \vec{p} + \vec{r} \times \vec{F} \quad\Rightarrow  \vec{v} = \frac{\mathrm{d}\vec{r}}{\mathrm{d}t} \text{and} \vec{F} = \frac{\mathrm{d}\vec{p}}{\mathrm{d}t} \\
&= \vec{v} \times (m\vec{v}) + \vec{r} \times (f(r)\hat{r}) \quad\Rightarrow  \text{for a central force}, \vec{F} = f(r)\hat{r}
\end{aligned}
$$

$$
=m\underbrace{(\vec{v}\times\vec{v})}_{0}
+f(r)\underbrace{(\vec{r}\times\hat{r})}_{0}=0,
$$

$$
= 0
$$

So for any central force with $\vec{F} = f(r)\hat{r}$, the angular momentum of the system is conserved (assuming constant mass).

::::{tip} Quick Questions

1. What is the torque due to a central force? Comment on this answer using the definition of torque from the central force and the definition of the net torque from Newton’s second law.

::::

(sec-10-2-3)=
### 10.2.3 Motion will occur on a plane

The motion of a particle under the action of a central force will take place on a 2-D plane even if the particle’s position is defined in a 3-D coordinate system. [Figure 10.2](#fig-10-2) shows a vector diagram of the angular momentum. The angular momentum is defined as the vector cross product of $\vec{r} \times \vec{p} = m(\vec{r} \times \vec{v})$. That means that the angular momentum vector is perpendicular to both the radial vector and the velocity vector (see diagram).

<!-- Source PDF page 219; printed label 210. -->

:::{figure} ../images/figures/figure-10-2.png
:label: fig-10-2
:enumerator: 10.2
:alt: Figure shows the angular momentum vector pointing away from a plane defined by the radial and velocity vectors.
:width: 208px

Vector diagram for the angular momentum, $\vec{L}$. Recall that $\vec{L} = \vec{r}\times (m\vec{v})$ and will therefore be perpendicular to both $\vec{r}$ and $\vec{v}$.
:::

In the previous section, we showed that the angular momentum is constant under a central force. That includes both magnitude and direction. Since $\vec{L}$ defines the normal that is perpendicular to the plane given by $\vec{r}$ and $\vec{v}$, that plane must also be constant (otherwise the direction of $\vec{L}$ would change). So both the radius and velocity vectors are confined and motion will only occur on this 2-D plane (e.g., the plane in [Figure 10.2](#fig-10-2)).

(sec-10-3)=
## 10.3 Equation of Motion for a Central Force

Since motion under a central force occurs on a 2-D plane (see [Chapter 10.2.3](#sec-10-2-3)), we can simplify the motion of a particle under a central force. It is generally convenient to use polar coordinates (see [Chapter 1.2](#sec-1-2)).

A central force has the form of $\vec{F} = f(r)\hat{r}$. If this is the only force acting on a particle, then we can also use Newton’s second law to say that $\vec{F} = m\vec{a}$ (for a constant particle mass). Thus, we can say that $f(r)\hat{r} = m\vec{a}$.

In polar coordinates, $\vec{a}$ is written as:

$$
\vec{a} = \underbrace{(\ddot{r} - \dot{\theta}^{2}r)}_{a_{r}}\hat{r}+\underbrace{(2\dot{\theta}\dot{r} + \ddot{\theta}r)}_{a_{\theta}}\hat{\theta}
$$

where we have a radial component of the acceleration and a tangential component (azimuthal or $\theta$ component). But the central force is radial only. This is a definition of a central force. As a consequence, we can make two conclusions about the acceleration.

**1)** The radial equation of motion is $m\vec{a}_{r}= f(r)\hat{r}$ because both act in the radial direction.

```{math}
:label: eq-10-3
:enumerator: 10.3

f(r)\hat{r} = m\vec{a}_{r}= m(\ddot{r} - \dot{\theta}^{2}r)\hat{r}
```

**2)** The tangential acceleration is $\vec{a}_{\theta}$ = 0 because central forces are only radial in direction. Setting the tangential acceleration component to zero, we get:

$$
\begin{aligned}
0 &= 2\dot{\theta}\dot{r} + \ddot{\theta}r \\
0 &= \frac{1}{r} \frac{\mathrm{d}}{\mathrm{d}t} (r^{2}\dot{\theta})
\end{aligned}
$$

where the latter equation can be expanded to recover the $\vec{a}_{\theta}$ terms. Recall that this comes from the definition of the radial vector in polar coordinates (see [Chapter 1.2](#sec-1-2) for a refresher).

In the above equation, we have a time derivative equal to zero. If you have a time derivative equal to zero, that means the term in the derivative is a constant.

```{math}
:label: eq-10-4
:enumerator: 10.4

r^{2}\dot{\theta} = \mathrm{constant}
```

<!-- Source PDF page 220; printed label 211. -->

::::{tip} Quick Question

1. Show that $\dfrac{1}{r}\dfrac{\mathrm{d}}{\mathrm{d}t}(r^{2}\dot{\theta}) = 2\dot{\theta}\dot{r} + \ddot{\theta}r$ by applying the time derivative.

::::

Note that we can also get to the conclusion that $r^{2}\dot{\theta}$ is constant using the angular momentum instead of Newton’s second law. For the angular momentum, we have $\vec{L} = \vec{r}\times \vec{p} = \vec{r}\times (m\vec{v})$. In polar coordinates, $\vec{v} = \dot{r}\hat{r} + \dot{\theta}r\hat{\theta}$ ([Chapter 1.2](#sec-1-2)), so

$$
\vec{L} = (r\hat{r}) \times m(\dot{r}\hat{r} + \dot{\theta}r\hat{\theta})
$$

$$
=m\dot{r}r\underbrace{(\hat{r}\times\hat{r})}_{0}
+m\dot{\theta}r^2(\hat{r}\times\hat{\theta})
$$

$$
= m\dot{\theta}r^{2}\hat{k} \quad\Rightarrow  \text{for cylindrical coordinates}$$

Since $\vec{L}$ is a constant, the magnitude of $\vec{L}$ is also a constant. The magnitude of $\vec{L}$ is

```{math}
:label: eq-10-5
:enumerator: 10.5

|\vec{L}| = m\dot{\theta}r^{2}= \mathrm{constant}
```

Since $m$ is also a constant for our particle (assumed), we get that $\dot{\theta}r^{2}$ must be a constant.

(sec-10-4)=
## 10.4 Effective Potential

The effective potential is used to simplify complex problems involving central forces. For central forces, the motion occurs in a 2-D plane, so we can use plane polar coordinates to describe the motion. (Note that polar coordinates are convenient because the potential energy for the central force is radial.) In polar coordinates, the energy equations are:

$$
\begin{aligned}
U &= -\int \vec{F} \cdot \mathrm{d}\vec{r} = -\int f(r)\mathrm{d}r \\
K &= \frac{1}{2} mv^{2}= \frac{1}{2} m(\dot{r}^{2}+ r^{2}\dot{\theta}^{2})
\end{aligned}
$$

We can use Equation 10.5 to re-write the kinetic energy in terms of the linear velocity $\dot{r}$

and the angular momentum using $\dot{\theta}=L/(mr^2)$.

```{math}
:label: eq-10-6
:enumerator: 10.6

K = \frac{1}{2} m\dot{r}^{2}+ \frac{1}{2} \frac{L^{2}}{mr^{2}}
```

The total energy of the system is then:

$$
\begin{aligned}
E &= K + U \\
E &= \frac{1}{2} m\dot{r}^{2}+ \frac{1}{2} \frac{L^{2}}{mr^{2}} + U(r)
\end{aligned}
$$

where $U(r)$ represents the potential produced by the central force. The first term depends only on $\dot{r}$ whereas the other two terms depend only on $r$ ($m$ and $L$ are constant).

```{math}
:label: eq-10-7
:enumerator: 10.7

E=\underbrace{\frac12m\dot{r}^2}_{\dot{r}\text{ term}}
+\underbrace{\frac12\frac{L^2}{mr^2}+U(r)}_{r\text{ terms}}.
```

<!-- Source PDF page 221; printed label 212. -->

This should look familiar. This is a 1-D energy equation. You have the energy entirely expressed along one coordinate axis. For example, when we looked at a mass and spring, $K = \frac{1}{2} m\dot{x}^{2}$ and $U = \frac{1}{2} kx^{2}$, such that $E = \frac{1}{2} m\dot{x}^{2}+ \frac{1}{2} kx^{2}$, all the energy is along one axis $(x)$. So the energy equation for a central force can be simplified into a 1-D energy equation with an additional $r$ term. By definition, the potential energy will depend on position alone. So we can combine the two $r$-terms into an *effective potential energy*, $U_{eff}$:

```{math}
:label: eq-10-8
:enumerator: 10.8

U_{eff}= \frac{1}{2} \frac{L^{2}}{mr^{2}} + U(r)
```

where the first term is related to the angular momentum and is often called the centrifugal potential. The second term is the potential due to the central force itself.

::::{admonition} Effective Potential

The effective potential energy is a mathematical description of two energy terms that each depend on the radial position only. You have a component from the central force potential and a component called the centrifugal potential. The effective potential can be considered a representative potential energy.

::::

Coming back to our energy equation, we have:

```{math}
:label: eq-10-9
:enumerator: 10.9

E = \frac{1}{2} m\dot{r}^{2}+ U_{eff}
```

This looks exactly like a 1-D energy problem, even though the system may be in a 3-D space and moving in a 2-D plane. By cutting back on the dimensions, we make the math much easier.

We can re-write Equation 10.9 as follows (solving for $\dot{r}^{2})$:

$$
\dot{r}^{2}= \frac{2}{m} (E - U_{eff})
$$

The term $\dot{r}^{2}$ is always positive or zero. So if $\dot{r}^{2}\ge 0$, then

$$
\begin{aligned}
\frac{2}{m} (E - U_{eff}) &\ge 0 \\
E &\ge U_{eff}
\end{aligned}
$$

So with just the effective potential, we can start to get an idea of the allowed properties in the system. The system energy must be at least equal to the effective potential.

::::{prf:example}
:label: example-10-1
:enumerator: 10-1

A particle of mass $m$, energy $E$, and angular momentum of magnitude $L$ moves in an attractive inverse-cube field $f(r)=-\gamma/r^3$, where $\gamma>0$. **Find the possible radius $r$ at an instant when $\dot r=0$. When does this condition correspond to a turning point, and when can the orbit be circular?**

<!-- Source PDF page 222; printed label 213. -->

**Solution**

The energy equation for our central force is $E = \frac{1}{2} m\dot{r}^{2}+U_{eff}$. If $\dot{r}$ = 0, then $E = U_{eff}$. The potential of the central force is:

$$
\begin{aligned}
U(r) &= -\int f(r)\,\mathrm{d}r \\
U(r) &= -\int (- \frac{\gamma}{r^{3}})\mathrm{d}r \\
U(r) &= - \frac{\gamma}{2r^{2}}
\end{aligned}
$$

So our effective potential is:

$$
\begin{aligned}
U_{eff}&= \frac{1}{2} \frac{L^{2}}{mr^{2}} + U(r) \\
U_{eff}&= \frac{1}{2} \frac{L^{2}}{mr^{2}} - \frac{\gamma}{2r^{2}} \\
U_{eff}&= \frac{1}{2r^{2}} \Bigg(\frac{L^{2}}{m} - \gamma \Bigg)
\end{aligned}
$$

At an instant when $\dot r=0$, we have:

$$
E = \frac{1}{2r^{2}} \Bigg(\frac{L^{2}}{m} - \gamma \Bigg)
$$

$$
r^{2}= \frac{1}{2E} \Bigg(\frac{L^{2}}{m} - \gamma \Bigg)
$$

$$
r=\sqrt{\frac{1}{2E}\left(\frac{L^2}{m}-\gamma\right)}.
$$

The square-root expression gives a finite positive radius when $E\ne 0$ and $(L^2/m-\gamma)/E>0$. The radial equation of motion is

$$
m\ddot r=-\frac{\mathrm{d}U_{eff}}{\mathrm{d}r}
=\frac{L^2/m-\gamma}{r^3}.
$$

If $L^2/m-\gamma\ne 0$, then $\ddot r\ne 0$ and the radius above is a turning point. An orbit at constant radius requires $L^2/m=\gamma$. In that case $U_{eff}=0$ and $\dot r=0$ implies $E=0$. The initial radius then sets the radius of the circular orbit.

::::

(sec-10-5)=
## 10.5 Effective Force

If you have an effective potential, then you can define an effective force associated with that effective potential. This is not a true force, however. The only true force acting on the system is the central force. We’re just treating the constant angular momentum as an additional potential term and therefore creating an effective “force” that produces it. This is why we use the term “effective”, because it has an effect on the system that represents the motion, but it is not a real force. The effective force is a mathematical construct.

<!-- Source PDF page 223; printed label 214. -->

In general, we can get the force from the gradient of a potential, $\vec{F} = -\vec{\nabla}U$. Since our potential only depends on position $r$, we only care about the $r$ component of the gradient.

$$
\begin{aligned}
\vec{F}_{eff}&= - \frac{\partial U_{eff}}{\partial r} \hat{r} \\
&= - \frac{\partial}{\partial r} \Bigg(\frac{1}{2} \frac{L^{2}}{mr^{2}} + U(r)\Bigg)\hat{r}
\end{aligned}
$$

$$
= -\Bigg(- \frac{L^{2}}{mr^{3}} \Bigg)\hat{r} - \frac{\mathrm{d}U(r)}{\mathrm{d}r} \hat{r}
$$

$$
= \frac{L^{2}}{mr^{3}} \hat{r} - \frac{\mathrm{d}U(r)}{\mathrm{d}r} \hat{r}
$$

The effective force has two terms. The first term comes from the angular momentum of the system (the centrifugal potential) and the second term comes from the central force.

::::{prf:example}
:label: example-10-2
:enumerator: 10-2

A modification of Earth’s gravitational field is often described as
$U(r)=-\dfrac{\gamma}{r}\left(1+\dfrac{\varepsilon}{r^2}\right)$

where $\gamma$ and $\varepsilon$ are constants. **What is the effective force associated with this potential?** Assume a particle of mass $m$ and an angular momentum of $L$.

**Solution**

The effective force is given by $\vec{F}_{eff}= -\vec{\nabla}U_{eff}$.

$$
\begin{aligned}
\vec{F}_{eff}&= - \frac{\partial U_{eff}}{\partial r} \hat{r} \\
\vec{F}_{eff}&= - \frac{\partial}{\partial r} \Bigg[\frac{1}{2} \frac{L^{2}}{mr^{2}} + U(r)\Bigg]\hat{r}
\end{aligned}
$$

$$
\vec{F}_{eff}= - \frac{\partial}{\partial r} \Bigg[\frac{1}{2} \frac{L^{2}}{mr^{2}} - \frac{\gamma}{r} \bigg(1 + \frac{\varepsilon}{r^{2}} \bigg)\Bigg]\hat{r}
$$

$$
\vec{F}_{eff}= -\Bigg(- \frac{L^{2}}{mr^{3}} + \frac{\gamma}{r^{2}} + \frac{3\gamma \varepsilon}{r^{4}} \Bigg)\hat{r}
$$

$$
\vec{F}_{eff}= \Bigg(\frac{L^{2}}{mr^{3}} - \frac{\gamma}{r^{2}} - \frac{3\gamma \varepsilon}{r^{4}} \Bigg)\hat{r}
$$

::::

(sec-10-6)=
## 10.6 Example: Gravity as a Central Force

The gravitational force has the form $f(r)\hat{r}$ and is therefore a central force:

$$
\vec{F} = - \frac{GMm}{r^{2}} \hat{r}
$$

<!-- Source PDF page 224; printed label 215. -->

The gravitational force also falls under a class of forces that are called inverse-square laws. Any force proportional to $r^{-2}$ follows an inverse-square law.

What is the effective potential for a system moving under a gravitational force?

$$
\begin{aligned}
U_{eff}&= \frac{1}{2} \frac{L^{2}}{mr^{2}} + U(r) \\
&= \frac{1}{2} \frac{L^{2}}{mr^{2}} - \frac{GMm}{r}
\end{aligned}
$$

Recall that

$$
U(r) = -\int \vec{F} \cdot \mathrm{d}\vec{r} = - \frac{GMm}{r}
$$

relative to $U$ = 0 at infinity.

**1) Consider the case where** $L$ = 0**:** $L$ = 0 is a special case where an object has no angular momentum. That means the object only has motion along the radial direction (e.g., recall that $L = m\dot{\theta}r^{2}$, so if $L$ = 0, then $\dot{\theta}$ = 0 and $\dot{\vec{r}} = \dot{r}\hat{r}$ ).

If $L$ = 0, then $U_{eff}= U(r)$. That is, the effective potential is just the gravitational potential. In terms of the allowed energies, we have:

$$
\begin{aligned}
E &= \frac{1}{2} m\dot{r}^{2}- \frac{GMm}{r} \\
E &\ge - \frac{GMm}{r}
\end{aligned}
$$

because $\dot{r}^{2}\ge 0$.

[Figure 10.3](#fig-10-3) shows the potential energy for an object moving under the gravitational force when $L$ = 0. The blue curve shows $U_{grav}$ and the shaded in area shows the allowed energies, $E > U_{grav}$. All constants are given arbitrary values for the purposes of plotting. Note that $E$ can be positive, depending on the value of $\dot{r}$. We can only define the minimum allowed energy at each radius. For the actual motion within this system, we need to solve the equation:

$$
\dot{r}^{2}= \frac{2}{m} \bigg(E + \frac{GMm}{r} \bigg)
$$

$$
\frac{\mathrm{d}r}{\mathrm{d}t}
=\pm\sqrt{\frac{2}{m}\left(E+\frac{GMm}{r}\right)}.
$$

$$
\frac{\mathrm{d}r}{\sqrt{E+GMm/r}}=\pm\sqrt{\frac{2}{m}}\,\mathrm{d}t.
$$

If you know the system energy, $E$, you can then solve for how the position changes with time $r(t)$ by integrating both sides.

<!-- Source PDF page 225; printed label 216. -->

:::{figure} ../images/figures/figure-10-3.png
:label: fig-10-3
:enumerator: 10.3
:alt: The gravitational potential rises from large negative values toward zero as separation grows. Shading marks energies above the potential.
:width: 488px

The allowed energies for a system in a gravitational potential with no angular momentum $(L$ = 0). Blue curve shows the potential from gravity and the shaded in area shows the allowed values of energy.
:::

::::{tip} Quick Questions

1. What is $\dot{r}$ if $E = - \frac{GMm}{r}$, which is the minimum allowed value? What does this value mean?

::::

**2) Consider the case where** $L \neq 0$**:** If $L$ is non-zero, then the system has angular momentum, and that angular momentum is constant. If $L \neq 0$, then

$$
U_{eff}= \frac{1}{2} \frac{L^{2}}{mr^{2}} - \frac{GMm}{r}
$$

[Figure 10.4](#fig-10-4) shows the effective potential (purple curve) for an object under the potential $U_{eff}$. The figure compares the effective potential with the centrifugal potential (red curve) and the gravitational potential (blue curve). The constants are given arbitrary values.

The effective potential still sets the minimum value of energy that a system can have. That is, we still have the condition $E \ge U_{eff}$ because $\dot{r}^{2}\ge 0$. So the effective potential curve $U_{eff}$ in [Figure 10.4](#fig-10-4) shows the minimum allowed energy of the system. Note that this curve has a distinct shape with a local minimum in the potential. This shape has a profound impact on how objects in this potential are going to move.

At an instant when $\dot r=0$, the velocity is purely transverse because the angular momentum is nonzero. The radius can be at a radial turning point or remain constant on a circular orbit.

<!-- Source PDF page 226; printed label 217. -->

:::{figure} ../images/figures/figure-10-4.png
:label: fig-10-4
:enumerator: 10.4
:alt: A positive centrifugal term and negative gravitational term combine to give an effective potential with a minimum at finite radius.
:width: 488px

The effective potential energy for a system moving in a gravitational field. The effective potential is in purple. The potential from gravity is in blue and the centrifugal potential is in red. The functions use arbitrary constants and units for plotting.
:::

Let’s find the possible radii at which $\dot r=0$. We will substitute $\gamma=GMm$ to make the math a bit easier to read:

$$
E = U_{eff}
$$

$$
0 = U_{eff}- E
$$

$$
\begin{aligned}
0 &= \frac{1}{2} \frac{L^{2}}{mr^{2}} - \frac{\gamma}{r} - E \quad\Rightarrow  U_{eff}= \frac{1}{2} \frac{L^{2}}{mr^{2}} - \frac{\gamma}{r} \\
0 &= \frac{L^{2}}{m} - 2\gamma r - 2Er^{2}\quad\Rightarrow  \text{multiply by }2r^{2}
\end{aligned}
$$

For $E\ne 0$, the equation is quadratic in $r$, with solutions

$$
r=\frac{-(-2\gamma)\pm\sqrt{(-2\gamma)^2-4(-2E)(L^2/m)}}{2(-2E)}
=\frac{\gamma\pm\sqrt{\gamma^2+2EL^2/m}}{-2E}.
$$

The roots give physical turning radii only when they are real and positive. There are two distinct positive roots when $E_{\min}<E<0$, where $E_{\min}=-m\gamma^2/(2L^2)$. At $E=E_{\min}$ the roots coincide, and below $E_{\min}$ there are no real roots. When $E=0$, the equation is linear and gives one positive turning radius, $r=L^2/(2m\gamma)$.

::::{tip} Quick Question

1. Look at [Figure 10.4](#fig-10-4). How many times does the curve $U_{eff}(r)$ cross the energy levels $E=-0.1$ and $E=0.1$? What do the crossing radii represent?

::::

<!-- Source PDF page 227; printed label 218. -->

Let’s consider a few cases.

**Case (1)** $E = E_{\min}$: [Figure 10.4](#fig-10-4) shows that there is an energy minimum, $E_{\min}$. A system with $E = E_{\min}$ is a special case.

First, we need to find the value of $E_{\min}$. We can do that by finding the position when the potential has a local minimum by taking the derivative of $U_{eff}$ with respect to $r$.

$$
\begin{aligned}
\frac{\mathrm{d}U_{eff}}{\mathrm{d}r} &= 0 \\
0 &= \frac{\mathrm{d}}{\mathrm{d}r} \Bigg(\frac{1}{2} \frac{L^{2}}{mr^{2}} - \frac{\gamma}{r} \Bigg)
\end{aligned}
$$

$$
\begin{aligned}
0 &= - \frac{L^{2}}{mr^{3}} + \frac{\gamma}{r^{2}} \\
0 &= - \frac{L^{2}}{m} + \gamma r \\
r_{\min}&= \frac{L^{2}}{\gamma m}
\end{aligned}
$$

The energy at this minimum position is:

$$
\begin{aligned}
0 &= \frac{L^{2}}{m} - 2\gamma r_{\min}- 2E_{\min}r_{\min}^{2} \\
0 &= \frac{L^{2}}{m} - 2\gamma \Bigg(\frac{L^{2}}{\gamma m} \Bigg) - 2E_{\min}\Bigg(\frac{L^{2}}{\gamma m} \Bigg)^{2}
\end{aligned}
$$

$$
0 = 1 - 2 - 2E_{\min}\Bigg(\frac{L^{2}}{\gamma ^{2}m} \Bigg)
$$

$$
E_{\min}= - \frac{1}{2} \frac{m\gamma ^{2}}{L^{2}}
$$

The values of $r_{\min}$ and $E_{\min}$ represent a special case where there is only one unique solution to the quadratic equation. If you sub $E = E_{\min}$ into the quadratic equation for $r$, you will get that $r = r_{\min}$ as the only solution, as expected.

::::{tip} Quick Question

1. Verify that $E = - \frac{1}{2} \frac{m\gamma ^{2}}{L^{2}}$ gives only one unique solution for $r$ in the quadratic equation.

::::

When $E = E_{\min}$, it means that your orbital solution has the minimum allowed potential energy and it can only orbit with a single, fixed radius. This solution describes a *circular* *orbit*.

**Case (2)** $E > E_{\min}$ **and** $E < 0$: Consider [Figure 10.4](#fig-10-4) for a particle with an energy of $E = -0.2$. This energy puts the system just above the minimum effective potential curve. With that energy, the allowed radii for the particle are between $r \approx 0.1$ and $r \approx 0.24$ (under the condition $E \ge U_{eff}$ in [Figure 10.4](#fig-10-4)).

<!-- Source PDF page 228; printed label 219. -->

That is, for radii of $r < 0.1$ and $r > 0.24, E = -0.2$ would be below the effective potential curve, which is not allowed.

This scenario describes a *bound elliptical orbit*. The particle can move freely from $r \approx 0.1$ to $r \approx 0.24$ and back again all with the same energy (energy is conserved). The positions of $r \approx 0.1$ and $r \approx 0.24$ are special, because they are where $\dot{r}$ is instantaneously zero, but in this case, the radial velocity does not stay zero (unlike in Case 1).

Let’s say the particle starts at $t$ = 0 at $r \approx 0.1$. At this instantaneous moment, $E = U_{eff}$, so $\dot{r} = 0 (K_{r}$ = 0). But this is an instantaneous moment. The particle is allowed to move to larger radii (given its energy), but $E = K_{r}+U_{eff}$ will still be constant, so as $U_{eff}$ drops toward larger radii, $K_{r}$ will increase. As the particle approaches $r \approx 0.24, E \rightarrow U_{eff}$ and $K_{r}\rightarrow$ 0 again. The particle cannot travel further radially (it does not have enough energy) and instead, it will turn around back toward the origin. Thus, the $r \approx 0.1$ and $r \approx 0.24$ points are the turnaround points in this elliptical orbit. The motion is bounded by these two limits. We’ll discuss elliptical orbits in more detail in [Chapter 11](#ch-11).

**Case (3)** $E > 0$: If the energy is positive, then the quadratic equation for radius:

$$
r=\frac{\gamma\pm\sqrt{\gamma^2+2EL^2/m}}{-2E}
$$

will have one positive and one negative solution. Since negative radii are unphysical (by definition), this case describes an *unbound orbit*. Unbound orbits arise when systems have too much energy to be contained by the gravitational field. We will come back to these orbits in [Chapter 11](#ch-11).

::::{tip} Quick Question

1. Convince yourself that there are two positive solutions for $r$ if $E > E_{\min}$ but $E < 0$. Set $E = - \frac{1}{4} \frac{m\gamma ^{2}}{L^{2}}$ to test this assumption.

2. Convince yourself that there is only one positive solution for $r$ if $E > 0$. Set $E = \frac{m\gamma ^{2}}{L^{2}}$ to test this assumption.

::::

::::{admonition} Orbits and Inverse Square Laws

Gravity is a central force that follows an inverse-square law. But mathematically, any

central force that obeys an inverse-square law of the form $\vec{F}=-(\gamma/r^2)\hat{r}$, where $\gamma$ is a

constant, reproduces the orbital solutions discussed in this section. The properties of bound and unbound orbits can be directly linked back to the amount of energy in the system relative to the effective potential. For example, planets orbit the Sun because they have angular momentum (for the orbit), but they do not have enough energy to escape the Sun (their orbits are bound). See [Chapter 11](#ch-11) for more details.

::::

<!-- Source PDF page 229; printed label 220. -->

::::{prf:example}
:label: example-10-3
:enumerator: 10-3

In [Sample Problem 10-2](#example-10-2), we used a modification of Earth’s gravitational field described

as $U(r)=-\dfrac{\gamma}{r}\left(1+\dfrac{\varepsilon}{r^2}\right)$. Take $\gamma>0$ and $\varepsilon>0$. A particle of mass $m$ has angular momentum of magnitude $L$. **For which values of $L$ can the particle have a circular orbit? Find the possible radii and determine their radial stability.**

**Solution**

For a circular orbit, the radial velocity and acceleration must both vanish. A candidate radius therefore satisfies $\mathrm{d}U_{eff}/\mathrm{d}r=0$. For this system,
$U_{eff}=L^2/(2mr^2)+U(r)$,

where $U(r)$ is the potential given in the equation. If you plot the effective potential, depending on the constants, you will get a curve that looks like:

:::{figure} ../images/figures/figure-10-5.png
:label: fig-10-5
:enumerator: 10.5
:alt: Figure shows a graph of energy versus radius for the given effective energy of the problem.
:width: 310px

An example of $U_{eff}$ with arbitrary constants.
:::

The illustrated curve has two stationary points. Their existence depends on the constants.

To get the equations for a circular orbit, let’s first solve for the derivative and set that to be zero:

$$
\begin{aligned}
\frac{\mathrm{d}U_{eff}}{\mathrm{d}r} &= 0 \\
0 &= \frac{\mathrm{d}}{\mathrm{d}r} \Bigg[\frac{1}{2} \frac{L^{2}}{mr^{2}} - \frac{\gamma}{r} \bigg(1 + \frac{\varepsilon}{r^{2}} \bigg)\Bigg]
\end{aligned}
$$

$$
\begin{aligned}
0 &= - \frac{L^{2}}{mr^{3}} + \frac{\gamma}{r^{2}} + \frac{3\gamma \varepsilon}{r^{4}} \\
0 &= - \frac{L^{2}r}{m} + \gamma r^{2}+ 3\gamma \varepsilon \quad\Rightarrow  \text{multiply by }r^{4}
\end{aligned}
$$

<!-- Source PDF page 230; printed label 221. -->

Let’s use the quadratic equation to solve for $r$.

$$
r=\frac{-(-L^2/m)\pm\sqrt{(-L^2/m)^2-4(\gamma)(3\gamma\varepsilon)}}{2\gamma}.
$$

When $L^4/m^2>12\gamma^2\varepsilon$, the quadratic gives two distinct positive circular radii:

$$
r=\frac{L^2/m\pm\sqrt{(L^2/m)^2-12\gamma^2\varepsilon}}{2\gamma}.
$$

The derivative $\mathrm{d}U_{eff}/\mathrm{d}r$ has the sign of the upward-opening quadratic above. It changes from positive to negative at the smaller radius, giving a local maximum and an unstable circular orbit. At the larger radius it changes from negative to positive, giving a local minimum and a stable circular orbit. See [Chapter 8.8](#sec-8-8) for the discussion of radial stability.

When $L^4/m^2=12\gamma^2\varepsilon$, the two roots coincide at $r=L^2/(2m\gamma)$. The derivative vanishes there but stays positive on both sides. The effective potential has a stationary inflection, so there is an exact circular orbit at the repeated root with no stable small radial oscillations. When $L^4/m^2<12\gamma^2\varepsilon$, neither circular radius exists.

::::

(sec-10-7)=
## 10.7 Real World Application

Planets, comets, and asteroids have bound orbits around the Sun. That means, they do not have enough energy to escape the Sun. If an object enters the Solar System with too much energy $(E > 0)$ it will not stick around. That exact event happened with the first-detected interstellar asteroid, ‘Oumuamua.

It was discovered on 19 October 2017 by Robert Weryk (a Canadian) using the University of Hawai‘i Pan-STARRS1 telescope and was noted to be moving very quickly. With more observations, it was found to have an unbound orbit. The figure below shows the orbit of ‘Oumuamua relative to the Solar System planets. The Sun’s gravitational field deflected its motion, but isn’t enough to keep ‘Oumuamua from escaping. This type of orbit is called a *hyperbolic orbit* (more on this in [Chapter 11](#ch-11)).

Based on its orbital properties, it was determined that ‘Oumuamua originated from outside the Solar System, making it the first detected asteroid to have come from another star. It was subsequently given the name ‘Oumuamua, which roughly means “first visitor from far away” in Hawaiian. It is also the first entry in a whole new asteroid classification system,

<!-- Source PDF page 231; printed label 222. -->

“1I”, where the “I” indicates it's an interstellar object.

:::{figure} ../images/figures/figure-10-6.png
:label: fig-10-6
:enumerator: 10.6
:alt: Figure shows the hyperbolic orbit of Oumuamua with a zoomed-out look for the whole Solar System and a zoomed in look with the inner planets.
:width: 585px

The orbit of ‘Oumuamua. Image credit: ESO.
:::

For more information: NASA’s [basic information page on ‘Oumuamua](https://solarsystem.nasa.gov/asteroids-comets-and-meteors/comets/oumuamua/in-depth/) has some good introductory reading plus an animation of the object’s orbit near its closest approach to the Sun and this [NASA article highlights how much and how little we know about ‘Oumuamua](https://solarsystem.nasa.gov/news/482/10-things-mysterious-oumuamua/).

<!-- Source PDF page 232; printed label 223. -->

(sec-10-8)=
## 10.8 Summary

::::{important} Key Takeaways

This chapter introduces the central forces, which are a class of conservative forces that only have a radial dependence.

$$
\vec{F} = f(r)\hat{r}
$$

All motion under a central force takes place in a 2-D plane because these forces also conserve angular momentum

$$
L = m\dot{\theta}r^{2}= \mathrm{constant}
$$

As a result, the motion of a particle under a central force can be simplified greatly. Since central forces are also conservative forces, they can be described by a potential energy

$$
\vec{F} = -\vec{\nabla}U = - \frac{\partial U}{\partial r} \hat{r}
$$

which only depends on position.

Using energy conservation, we can also write the kinetic energy in terms of position and a constant angular momentum.

$$
E = \frac{1}{2} m\dot{r}^{2}+ \frac{1}{2} \frac{L^{2}}{mr^{2}} + U(r)
$$

We define the effective potential as the sum of the centrifugal potential (from angular momentum) and the central force potential,

$$
U_{eff}= \frac{1}{2} \frac{L^{2}}{mr^{2}} + U(r)
$$

If the central force potential is known, one can predict the motion of objects. Some basic cases are:

1. $\dot{r}$ = 0: All motion is transverse (azimuthal) and $E = U_{eff}$.

2. $L$ = 0: All motion is along $\hat{r}$ and magnitude depends only on distance.

3. $L \neq 0$ and $\dot{r} \neq 0$: There will be a mix of linear and azimuthal motion and $E > U_{eff}$ because $\dot{r}^{2}$ is always positive.

<!-- Source PDF page 233; printed label 224. -->

A key central force is gravity. Gravity follows an inverse-square law, and its effective potential has a specific shape with a local minimum that represents a gravitational well where a particle can become bound to the central mass creating the gravitational field. We describe the motion of objects that are bound to the central mass as orbits. The shape of the orbit depends on the amount of energy.

1. For $E = E_{\min}$, the orbit is circular (there is only one unique solution for radius).

2. For $E_{\min}< E < 0$, the orbit is elliptical (there are two real solutions for radius).

3. For $E > 0$, the orbit is unbound (there are two solutions for radius, but only one is physical).

Elliptical orbits are discussed more in [Chapter 11](#ch-11).

::::

::::{important} Important Equations

**Central Force:**

$$
\vec{F}=f(r)\hat{r}=m\vec{a}_r=m(\ddot{r}-\dot{\theta}^2r)\hat{r}
$$

**Potential of a Central Force:**

$$
\vec{F}=-\vec{\nabla}U=-\frac{\partial U}{\partial r}\hat{r}
$$

**Constant Angular Momentum:**

$$
L = m\dot{\theta}r^{2} = \mathrm{constant}
$$

**Kinetic Energy:**

$$
K = \frac{1}{2} m\dot{r}^{2}+ \frac{1}{2} \frac{L^{2}}{mr^{2}}
$$

**Energy:**

$$
\begin{aligned}
E &= \frac{1}{2} m\dot{r}^{2}+ \frac{1}{2} \frac{L^{2}}{mr^{2}} + U(r) \\
E &= \frac{1}{2} m\dot{r}^{2}+ U_{eff}
\end{aligned}
$$

**Effective Potential Energy:**

$$
U_{eff}= \frac{1}{2} \frac{L^{2}}{mr^{2}} + U(r)
$$

**Effective Force:**

$$
\vec{F}_{eff}= -\vec{\nabla}U_{eff}
$$

**Radius and Energy at the Effective Potential Minimum for Gravity:**

$$
r_{\min}= \frac{L^{2}}{\gamma m}
$$

$$
E_{\min}= - \frac{1}{2} \frac{m\gamma ^{2}}{L^{2}} \text{for} \gamma = GMm \text{and} U = - \frac{\gamma}{r}
$$

::::

<!-- Source PDF page 234; printed label 225. -->

(sec-10-9)=
## 10.9 Practice Problems

See [Appendix C](#app-c) for answers to the practice problems.

::::{exercise}
:label: problem-10-1
:enumerator: 10-1

A particle is under the influence of a central force with a central potential energy defined

$$
\begin{aligned}
\text{as}: \\
U(r) &= \frac{k_{1}}{r^{3}} + \frac{k_{2}}{r^{2}}
\end{aligned}
$$

where $k_{1}$ and $k_{2}$ are positive constants. Find the vector equation of the force.

[Solution in Appendix C](#solution-10-1)

::::

::::{exercise}
:label: problem-10-2
:enumerator: 10-2

What is the effective force on a particle moving under the influence of a central force with a potential of $U(r) = \frac{1}{r^{2}}$. For an angular momentum $L$, find the effective force.

[Solution in Appendix C](#solution-10-2)

::::

::::{exercise}
:label: problem-10-3
:enumerator: 10-3

A particle of mass $m$ moves under the influence of a central force with a potential of $U(r) = - \frac{1}{r}$. For an angular momentum $L$, what is the effective potential of a circular orbit? Is this a stable or unstable point?

[Solution in Appendix C](#solution-10-3)

::::

::::{exercise}
:label: problem-10-4
:enumerator: 10-4

Plot the effective potential for the case where $U(r) = - \frac{m}{r^{2}}$ using arbitrary values for $m$ and $L$. Adjust the parameters and observe the effect on the curve.

[Solution in Appendix C](#solution-10-4)

::::

::::{exercise}
:label: problem-10-5
:enumerator: 10-5

A particle of mass $m$ moves in a circular orbit of radius $R$ under the influence of a central force with a potential of $U(r) = kmr^{4}$, where $k$ is a positive constant. Find its velocity and angular momentum.

[Solution in Appendix C](#solution-10-5)

::::

<!-- Source PDF page 235; printed label 226. -->

::::{exercise}
:label: problem-10-6
:enumerator: 10-6

Consider the modification of Earth’s gravitational field described by

$$
U(r) = -\frac{\gamma}{r}\left(1 + \frac{\varepsilon}{r^{2}}\right),
$$

where $\gamma$ and $\varepsilon$ are constants. A particle of mass $m$ is in a closed orbit in this gravitational potential with an angular momentum of $L$. What is the effective force associated with the potential?

[Solution in Appendix C](#solution-10-6)

::::

::::{exercise}
:label: problem-10-7
:enumerator: 10-7

The planet Mercury is close enough to the Sun that it feels a slight perturbation in its gravitational force. Assume that Mercury feels a central force with the form of $f(r) = - \frac{\gamma}{r^{2}} +\varepsilon r$, where $\gamma$ and $\varepsilon$ are constants. What is the effective potential from this force? (Remember you can have $U$ = 0 at any convenient radius.)

[Solution in Appendix C](#solution-10-7)

::::

::::{exercise}
:label: problem-10-8
:enumerator: 10-8

A particle of mass $m$ and angular momentum $L$ moves in a central force field that produces a potential that can be described by $U(r) = -Ae^{-\beta r^{3}}$, where $A$ and $\beta$ are constants. If the particle moves in a circular orbit of radius $r = R$, what is the magnitude of angular momentum necessary to maintain this circular orbit?

[Solution in Appendix C](#solution-10-8)

::::

::::{exercise}
:label: problem-10-9
:enumerator: 10-9

A particle of mass $m$ and angular momentum of $L$ experiences a central force that produces a potential of $U(r) = Ar^{2}$, where $A$ is a positive constant.

a) Sketch the effective potential for this system. Which potential (central force potential or centrifugal potential) dominates at small radii and which one dominates at large radii? (Hint: make sure your plot matches your expectations.)

b) If the system has an angular momentum of $L$ such that it is in a circular orbit, what is the radius of that circular orbit?

c) What is the energy of the particle?

[Solution in Appendix C](#solution-10-9)

::::

<!-- Source PDF page 236; printed label 227. -->

::::{exercise}
:label: problem-10-10
:enumerator: 10-10

A particle of mass $m$ and angular momentum of $L$ moves in a spiral path of $r = A\theta ^{2}$ under a central force. Assume that $A$ is a positive constant.

a) Find the equation for $\dot{r}$ relative to $L, m$, and $r$. (Hint, do not have any $\theta$ or $\dot{\theta}$ terms.)

b) What is the energy equation for this system in terms of $r$ only? Use $U(r)$ as the potential from the central force.

c) What is the potential energy from the central force?

d) What is the central force function?

[Solution in Appendix C](#solution-10-10)

::::

::::{exercise}
:label: problem-10-11
:enumerator: 10-11

A particle of mass $m$ and nonzero angular momentum of magnitude $L$ experiences a central force with potential $U(r)=-A/r^3$, where $A>0$.

a) Sketch the effective potential for this system. Which potential (central force potential or centrifugal potential) dominates at small radii and which one dominates at large radii? Hint: make sure your plot matches your expectations.

b) At what radius is the effective potential stationary?

c) What is the effective potential at this position?

d) Is this a stable or unstable position? How do you know?

[Solution in Appendix C](#solution-10-11)

::::

(check-10)=
## Before you move on

Why does a central force conserve angular momentum about its center?

Next · [11. Orbits and Kepler's Laws](ch-11-orbits-and-kepler-s-laws.md)
