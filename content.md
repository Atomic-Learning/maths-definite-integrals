# Definite Integrals

A definite integral represents the area under a function (and above the x-axis) between two specific points on the x-axis. It is written as:

$$
\int_{a}^{b} f(x) \text{d}x
$$

where $a$ and $b$ are the limits of integration, and $f(x)$ is the function being integrated. The variable following the character $\text{d}$ indicates the variable over which the integration is performed ($x$ in this case).

# Example

In the example below, $f(x) = 2x$ and we want to find the area under the curve from $x = 0$ to $x = 3$. This can be written as:

$$
\int_{0}^{3} 2x \text{d}x
$$

![A plot of the function $f(x)=2x$ with the area under the curve from $x=0$ to $x=3$ shaded, forming a right-angled triangle with a base length of 3 and height of 6](resources/integration_2x.png)

In the example above, we can calculate the area directly as it is a right-angled triangle with a base length of 3 and height of 6. The area of a triangle is given by $\frac{1}{2} \times \text{base} \times \text{height}$, so the area is:

$$
\frac{1}{2} \times 3 \times 6 = 9
$$

# Calculation

In many cases the definite integral of a function can be calculated analytically. In other cases it may be necessary or convenient to be approximate it using numerical methods.