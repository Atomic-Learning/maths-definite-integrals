#!/usr/bin/env python3
"""
Generate a graph showing f(x)=2x and the shaded area under the curve from x=0 to x=3.
Outputs to integration_area_graph.png in the same directory.
"""

import matplotlib.pyplot as plt
import numpy as np

LABEL_SIZE = 14
TICK_SIZE = 12
LEGEND_SIZE = 14
ANNOTATION_SIZE = 14

# Create figure and axis
fig, ax = plt.subplots(1, 1, figsize=(12, 6), dpi=150)

# Function values
x = np.linspace(-0.5, 3.5, 1000)
f_x = 2 * x

# Integration limits
a = 0.0
b = 3.0
x_fill = np.linspace(a, b, 500)
y_fill = 2 * x_fill

# Plot function and shaded area
ax.plot(x, f_x, color='darkorange', linewidth=2.5, label=r'$f(x)=2x$', alpha=0.9)
ax.fill_between(x_fill, y_fill, 0, color='royalblue', alpha=0.25, label=r'$\int_0^3 2x\,dx$')

# Mark integration bounds
ax.plot([a, a], [0, 2 * a], color='crimson', linestyle='--', linewidth=2.0, alpha=0.85)
ax.plot([b, b], [0, 2 * b], color='crimson', linestyle='--', linewidth=2.0, alpha=0.85)
ax.scatter([a, b], [2 * a, 2 * b], color='black', s=40, zorder=5)

# Bound labels
ax.text(a, -0.45, r'$x=0$', color='crimson', fontsize=ANNOTATION_SIZE, ha='center')
ax.text(b, -0.45, r'$x=3$', color='crimson', fontsize=ANNOTATION_SIZE, ha='center')
ax.text(1.7, 2.3, 'Area under function', color='midnightblue', fontsize=ANNOTATION_SIZE, ha='center')

# Axes, grid, and labels
ax.axhline(y=0, color='k', linewidth=0.8, alpha=0.5)
ax.axvline(x=0, color='k', linewidth=0.8, alpha=0.5)
ax.grid(True, alpha=0.3, linestyle='--', linewidth=0.5)
ax.set_xlabel('x', fontsize=LABEL_SIZE, fontweight='bold')
ax.set_ylabel('f(x)', fontsize=LABEL_SIZE, fontweight='bold')

# Limits and ticks
ax.set_xlim(-0.5, 3.5)
ax.set_ylim(-0.8, 7.0)
ax.set_xticks(np.arange(0, 4, 1))
ax.set_yticks(np.arange(0, 7, 1))
ax.tick_params(axis='both', labelsize=TICK_SIZE)

ax.legend(loc='upper left', fontsize=LEGEND_SIZE, framealpha=0.95)

plt.tight_layout()
plt.savefig('integration_2x.png', dpi=150, bbox_inches='tight', facecolor='white')
print('Generated: integration_2x.png')
plt.close()
