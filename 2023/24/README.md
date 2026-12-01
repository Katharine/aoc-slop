# Advent of Code 2023 - Day 24: Never Tell Me The Odds

## Part 1 (`part1.py`)

Ignoring the Z axis, each hailstone traces a 2D ray:
$$\mathbf{r}_i(t) = (x_i + v_{x,i} t,\; y_i + v_{y,i} t), \quad t \ge 0.$$

For every pair of hailstones $(A, B)$, solving $x_1 + v_{x,1} t_1 = x_2 + v_{x,2} t_2$ and $y_1 + v_{y,1} t_1 = y_2 + v_{y,2} t_2$ via Cramer's rule gives:
- Determinant $D = v_{x,2} v_{y,1} - v_{x,1} v_{y,2}$ (if $D = 0$, the rays are parallel and skipped).
- $t_1 = n_1 / D$ and $t_2 = n_2 / D$ with $n_1 = (y_2 - y_1) v_{x,2} - (x_2 - x_1) v_{y,2}$ and $n_2 = v_{x,1}(y_2 - y_1) - v_{y,1}(x_2 - x_1)$.

After normalizing the sign so $D > 0$, the intersection lies in the future for both hailstones iff $n_1 \ge 0$ and $n_2 \ge 0$, and falls within $[\text{lo}, \text{hi}]^2$ iff
$$\text{lo} \cdot D \le x_1 D + v_{x,1} n_1 \le \text{hi} \cdot D \quad \text{and} \quad \text{lo} \cdot D \le y_1 D + v_{y,1} n_1 \le \text{hi} \cdot D.$$

All checks use exact arbitrary-precision integer arithmetic, avoiding floating-point precision issues at $2 \times 10^{14} \dots 4 \times 10^{14}$.

- **Answer**: `14672`

## Part 2 (`part2.py`)

We want an initial rock position $\mathbf{P} = (X, Y, Z)$ and velocity $\mathbf{V} = (V_x, V_y, V_z)$ that collides with every hailstone $(\mathbf{p}_i, \mathbf{v}_i)$ at some time $t_i \ge 0$:
$$\mathbf{P} + t_i \mathbf{V} = \mathbf{p}_i + t_i \mathbf{v}_i \implies (\mathbf{P} - \mathbf{p}_i) \parallel (\mathbf{V} - \mathbf{v}_i).$$

Taking the cross product eliminates $t_i$:
$$(\mathbf{P} - \mathbf{p}_i) \times (\mathbf{V} - \mathbf{v}_i) = \mathbf{0} \implies \mathbf{P} \times \mathbf{V} = \mathbf{P} \times \mathbf{v}_i + \mathbf{p}_i \times \mathbf{V} - \mathbf{p}_i \times \mathbf{v}_i.$$

Because the nonlinear term $\mathbf{P} \times \mathbf{V}$ is identical for every hailstone, subtracting the equation for hailstone $j$ from hailstone $i$ yields three linear equations in the 6 unknowns $(X, Y, Z, V_x, V_y, V_z)$:
$$\mathbf{P} \times (\mathbf{v}_i - \mathbf{v}_j) + (\mathbf{p}_i - \mathbf{p}_j) \times \mathbf{V} = \mathbf{p}_i \times \mathbf{v}_i - \mathbf{p}_j \times \mathbf{v}_j.$$

Using two linearly independent pairs of hailstones gives a $6 \times 6$ linear system, which we solve exactly with `fractions.Fraction` Gaussian elimination and then verify against all 300 hailstones to confirm exact non-negative integer collision times.

- **Answer**: `646810057104753`
