#! /usr/bin/env python3
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import f_oneway, shapiro, levene
import statsmodels.api as sm
from statsmodels.stats.multicomp import pairwise_tukeyhsd

penguin_data_cleaned = pd.read_csv("../penguins_cleaned.csv", delimiter=",")

# Simplify species names
species_map = {
    "Adelie Penguin (Pygoscelis Adeliae)": "Adelie",
    "Chinstrap Penguin (Pygoscelis Antarctica)": "Chinstrap",
    "Gentoo Penguin (Pygoscelis Papua)": "Gentoo"
}

penguin_data_cleaned["Species"] = penguin_data_cleaned["Species"].replace(species_map)

adelie_data = penguin_data_cleaned[penguin_data_cleaned['Species'] == 'Adelie']

# Colors for Boxplots:
box_facecolor = "#c6dbef"   # light blue
box_edgecolor = "#08306b"   # navy
median_color = "#08306b"
point_color = "#6baed6"     # medium blue

# Check unique islands for Adelie
islands = sorted(adelie_data['Island'].unique())
print("Adelie islands:", islands)

metrics = [
    ('Body Mass (g)',      'Body Mass (g)'),
    ('Culmen Length (mm)', 'Culmen Length (mm)'),
    ('Culmen Depth (mm)',  'Culmen Depth (mm)'),
    ('Flipper Length (mm)','Flipper Length (mm)')
]

# ---------------------------------------------------------------------
# Plot + ANOVA + assumption checks
# ---------------------------------------------------------------------
fig, axes = plt.subplots(
    4, 1,
    figsize=(10, 16),
    sharex=False,
    constrained_layout=False
)
fig.subplots_adjust(hspace=0.4)  # Increase spacing between plots

for ax, (col, label) in zip(axes, metrics):
    # Drop any residual NaNs in this column
    adelie_metric = adelie_data.dropna(subset=[col]).copy()

    data_by_island = []
    for isl in islands:
        vals = adelie_metric[adelie_metric["Island"] == isl][col]
        data_by_island.append(vals)

    # ---------------- ANOVA ----------------
    F, p = f_oneway(*data_by_island)

    # ---------------- Assumption checks ----------------
    # Normality (Shapiro–Wilk per island)
    print(f"\n=== {label} ===")
    for isl, vals in zip(islands, data_by_island):
        if len(vals) >= 3:  # Shapiro needs at least 3 points
            W, p_norm = shapiro(vals)
            print(f"{isl}: Shapiro-Wilk p = {p_norm:.3f}")
        else:
            print(f"{isl}: too few samples for Shapiro-Wilk (n={len(vals)})")

    # Homogeneity of variance (Levene)
    if all(len(v) > 1 for v in data_by_island):
        W_lev, p_lev = levene(*data_by_island)
        print(f"Levene test p = {p_lev:.3f}")
    else:
        p_lev = np.nan
        print("Levene test not run (one or more groups have n <= 1).")

    # ---------------- Boxplots ----------------
    bp = ax.boxplot(
        data_by_island,
        tick_labels=islands,
        widths=0.5,
        patch_artist=True,
        boxprops=dict(facecolor=box_facecolor, edgecolor=box_edgecolor),
        medianprops=dict(color=median_color, linewidth=1.3),
        whiskerprops=dict(color=box_edgecolor),
        capprops=dict(color=box_edgecolor),
        flierprops=dict(marker="o", markerfacecolor=point_color,
                        markeredgecolor=box_edgecolor, markersize=4),
    )

    # Jittered points for each island (to show raw data)
    for i, isl in enumerate(islands):
        y_vals = data_by_island[i]
        x_vals = np.random.normal(loc=i + 1, scale=0.04, size=len(y_vals))
        ax.scatter(x_vals, y_vals, alpha=0.5, s=15, color=point_color, edgecolor="black", linewidth=0.3)

    ax.set_ylabel(label)

    # Simple, consistent title with ANOVA p-value
    ax.set_title(f"{label} by Island (Adelie only) – ANOVA p = {p:.3f}", fontsize=11)

# Shared x-axis label
axes[-1].set_xlabel("Island")

fig.suptitle("Adelie Penguins: Island Effect on Morphology", fontsize=13, y=0.97)

plt.show()

# Save the figure if you want
fig.savefig("adelie_island_morphology_anova.svg", format="svg")


def colored_boxplot(ax, data, pos, color):
    """Draw a single colored boxplot with black outlines."""
    bp = ax.boxplot(
        data,
        positions=[pos],
        widths=0.3,
        patch_artist=True,   # needed for facecolor
        boxprops=dict(facecolor=color, color='black', linewidth=1.5),
        medianprops=dict(color='black', linewidth=1.5),
        whiskerprops=dict(color='black', linewidth=1.3),
        capprops=dict(color='black', linewidth=1.3),
        flierprops=dict(marker='o', markerfacecolor=color,
                        markeredgecolor='black', markersize=5)
    )
    return bp

# --- Adelie-only data and basic settings (reuse from your culmen plot) ---
islands = sorted(adelie_data['Island'].unique())
sex_order = ['Female', 'Male']
sex_colors = {'Female': '#ff69b4', 'Male': '#1e90ff'}  # pink & blue

# Plot the Adelie Delta 15 N and Delta 13 C boxplots by Island and Sex
fig2, axes2 = plt.subplots(
    2, 1,
    figsize=(12, 8),
    sharex=False,
    constrained_layout=False
)

delta_metrics = [
    ('Delta 15 N (o/oo)', 'Delta 15 N (‰)'),
    ('Delta 13 C (o/oo)', 'Delta 13 C (‰)')
]

for ax, (col, label) in zip(axes2, delta_metrics):

    # --- ANOVA across islands (ignoring sex, just like your morphology ANOVA) ---
    groups_for_anova = [
        adelie_data[adelie_data['Island'] == isl][col]
        for isl in islands
    ]
    F, p = f_oneway(*groups_for_anova)

    island_centers = []
    pos = 1.0

    for island in islands:
        island_data = adelie_data[adelie_data['Island'] == island]

        island_pos = []

        for sex in sex_order:
            group = island_data[island_data['Sex'] == sex][col]
            if group.empty:
                continue

            # Colored boxplot (same style as culmen code)
            colored_boxplot(ax, group, pos, sex_colors[sex])

            # Jittered points for this sex
            x_jitter = np.random.normal(loc=pos, scale=0.04, size=len(group))
            ax.scatter(
                x_jitter,
                group,
                alpha=0.5,
                s=15,
                color=sex_colors[sex],
                edgecolors='black',
                linewidths=0.3
            )

            island_pos.append(pos)
            pos += 0.4  # spacing between Female and Male

        if island_pos:
            island_centers.append(np.mean(island_pos))
            pos += 0.6  # spacing between islands

    ax.set_ylabel(label)
    ax.set_title(
        f"Adelie Penguin {label} by Island and Sex – ANOVA p = {p:.3f}",
        fontsize=11
    )

# X-axis labels on the bottom plot
axes2[0].set_xticks(island_centers)
axes2[0].set_xticklabels(islands)
axes2[1].set_xticks(island_centers)
axes2[1].set_xticklabels(islands)
axes2[1].set_xlabel("Island")

# Legend (same as your culmen-length code)
handles = [
    plt.Rectangle((0, 0), 1, 1, facecolor=sex_colors['Female'], edgecolor='black'),
    plt.Rectangle((0, 0), 1, 1, facecolor=sex_colors['Male'], edgecolor='black')
]
fig2.legend(handles, ['Female', 'Male'], loc='upper right')

fig2.suptitle(f"Adelie Penguins: Islands Effect on Isotope Ratios", fontsize=13, y=0.97)


plt.show()
fig2.savefig("adelie_isotope_ratios_by_island_sex.svg", format="svg")