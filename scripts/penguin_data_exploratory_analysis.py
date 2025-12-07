#! /usr/bin/env python3

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats
from scipy.stats import zscore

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

df_plot = pd.read_csv("../penguins_cleaned.csv", delimiter=",")

# Simplify species names
species_map = {
    "Adelie Penguin (Pygoscelis Adeliae)": "Adelie",
    "Chinstrap Penguin (Pygoscelis Antarctica)": "Chinstrap",
    "Gentoo Penguin (Pygoscelis Papua)": "Gentoo"
}

df_plot["Species"] = df_plot["Species"].replace(species_map)

# Plot the Adelie Penguins Body Mass by Island and Sex
# Filter only Adelie Penguins
adelie_mask = df_plot['Species'].str.contains('Adelie', case=False, na=False)
df_adelie = df_plot[adelie_mask]

print("Data for Adelie Penguins only: \n", df_adelie.head())
islands = sorted(df_adelie['Island'].unique())
sex_order = ['Female', 'Male']
sex_colors = {'Female': '#ff69b4', 'Male': '#1e90ff'}  # pink & blue

fig, ax = plt.subplots(figsize=(10, 6))

positions = []
island_centers = []
pos = 1.0

for island in islands:
    island_data = df_adelie[df_adelie['Island'] == island]

    island_pos = []

    for sex in sex_order:
        group = island_data[island_data['Sex'] == sex]['Body Mass (g)']

        if group.empty:
            continue

        colored_boxplot(ax, group, pos, sex_colors[sex])
        island_pos.append(pos)
        pos += 0.4  # spacing between sexes

    if island_pos:
        island_centers.append(np.mean(island_pos))
        pos += 0.6  # spacing between islands

# Labeling
ax.set_xticks(island_centers)
ax.set_xticklabels(islands, rotation=0, ha='center')
ax.set_xlabel("Island")
ax.set_ylabel("Body Mass (g)")
ax.set_title("Adelie Penguin Body Mass by Island and Sex")

# Legend
handles = [
    plt.Rectangle((0, 0), 1, 1, facecolor=sex_colors['Female'], edgecolor='black'),
    plt.Rectangle((0, 0), 1, 1, facecolor=sex_colors['Male'], edgecolor='black')
]
plt.legend(handles, ['Female', 'Male'], loc='upper right')

plt.tight_layout()
plt.show()

# Save the figure
fig.savefig("adelie_body_mass_by_island_sex.svg", format="svg")

# Plot the Adelie Penguins Culmen Length by Island and Sex
# Filter only Adelie Penguins
adelie_mask = df_plot['Species'].str.contains('Adelie', case=False, na=False)
df_adelie = df_plot[adelie_mask]

print("Data for Adelie Penguins only: \n", df_adelie.head())
islands = sorted(df_adelie['Island'].unique())
sex_order = ['Female', 'Male']
sex_colors = {'Female': '#ff69b4', 'Male': '#1e90ff'}  # pink & blue

fig, ax = plt.subplots(figsize=(10, 6))

positions = []
island_centers = []
pos = 1.0

for island in islands:
    island_data = df_adelie[df_adelie['Island'] == island]

    island_pos = []

    for sex in sex_order:
        group = island_data[island_data['Sex'] == sex]['Culmen Length (mm)']

        if group.empty:
            continue

        colored_boxplot(ax, group, pos, sex_colors[sex])
        island_pos.append(pos)
        pos += 0.4  # spacing between sexes

    if island_pos:
        island_centers.append(np.mean(island_pos))
        pos += 0.6  # spacing between islands

# Labeling
ax.set_xticks(island_centers)
ax.set_xticklabels(islands, rotation=0, ha='center')
ax.set_xlabel("Island")
ax.set_ylabel("Culmen Length (mm)")
ax.set_title("Adelie Penguin Culmen Length by Island and Sex")

# Legend
handles = [
    plt.Rectangle((0, 0), 1, 1, facecolor=sex_colors['Female'], edgecolor='black'),
    plt.Rectangle((0, 0), 1, 1, facecolor=sex_colors['Male'], edgecolor='black')
]
plt.legend(handles, ['Female', 'Male'], loc='upper right')

plt.tight_layout()
plt.show()

# Save the figure
fig.savefig("adelie_culmen_length_by_island_sex.svg", format="svg")

# Plot the Adelie Penguins Culmen Depth by Island and Sex
# Filter only Adelie Penguins
adelie_mask = df_plot['Species'].str.contains('Adelie', case=False, na=False)
df_adelie = df_plot[adelie_mask]

print("Data for Adelie Penguins only: \n", df_adelie.head())
islands = sorted(df_adelie['Island'].unique())
sex_order = ['Female', 'Male']
sex_colors = {'Female': '#ff69b4', 'Male': '#1e90ff'}  # pink & blue

fig, ax = plt.subplots(figsize=(10, 6))

positions = []
island_centers = []
pos = 1.0

for island in islands:
    island_data = df_adelie[df_adelie['Island'] == island]

    island_pos = []

    for sex in sex_order:
        group = island_data[island_data['Sex'] == sex]['Culmen Depth (mm)']

        if group.empty:
            continue

        colored_boxplot(ax, group, pos, sex_colors[sex])
        island_pos.append(pos)
        pos += 0.4  # spacing between sexes

    if island_pos:
        island_centers.append(np.mean(island_pos))
        pos += 0.6  # spacing between islands

# Labeling
ax.set_xticks(island_centers)
ax.set_xticklabels(islands, rotation=0, ha='center')
ax.set_xlabel("Island")
ax.set_ylabel("Culmen Depth (mm)")
ax.set_title("Adelie Penguin Culmen Depth by Island and Sex")

# Legend
handles = [
    plt.Rectangle((0, 0), 1, 1, facecolor=sex_colors['Female'], edgecolor='black'),
    plt.Rectangle((0, 0), 1, 1, facecolor=sex_colors['Male'], edgecolor='black')
]
plt.legend(handles, ['Female', 'Male'], loc='upper right')

plt.tight_layout()
plt.show()

# Save the figure
fig.savefig("adelie_culmen_depth_by_island_sex.svg", format="svg")

# Plot the Adelie Penguins Flipper Length by Island and Sex
# Filter only Adelie Penguins
adelie_mask = df_plot['Species'].str.contains('Adelie', case=False, na=False)
df_adelie = df_plot[adelie_mask]

print("Data for Adelie Penguins only: \n", df_adelie.head())
islands = sorted(df_adelie['Island'].unique())
sex_order = ['Female', 'Male']
sex_colors = {'Female': '#ff69b4', 'Male': '#1e90ff'}  # pink & blue

fig, ax = plt.subplots(figsize=(10, 6))

positions = []
island_centers = []
pos = 1.0

for island in islands:
    island_data = df_adelie[df_adelie['Island'] == island]

    island_pos = []

    for sex in sex_order:
        group = island_data[island_data['Sex'] == sex]['Flipper Length (mm)']

        if group.empty:
            continue

        colored_boxplot(ax, group, pos, sex_colors[sex])
        island_pos.append(pos)
        pos += 0.4  # spacing between sexes

    if island_pos:
        island_centers.append(np.mean(island_pos))
        pos += 0.6  # spacing between islands

# Labeling
ax.set_xticks(island_centers)
ax.set_xticklabels(islands, rotation=0, ha='center')
ax.set_xlabel("Island")
ax.set_ylabel("Flipper Length (mm)")
ax.set_title("Adelie Penguin Flipper Length by Island and Sex")

# Legend
handles = [
    plt.Rectangle((0, 0), 1, 1, facecolor=sex_colors['Female'], edgecolor='black'),
    plt.Rectangle((0, 0), 1, 1, facecolor=sex_colors['Male'], edgecolor='black')
]
plt.legend(handles, ['Female', 'Male'], loc='upper right')

plt.tight_layout()
plt.show()

# Save the figure
fig.savefig("adelie_flipper_length_by_island_sex.svg", format="svg")


# Filter only Adelie Penguins
adelie_mask = df_plot['Species'].str.contains('Adelie', case=False, na=False)
df_adelie = df_plot[adelie_mask]

# Ensure island order is consistent
islands = sorted(df_adelie['Island'].unique())

sex_order = ['Female', 'Male']
sex_colors = {'Female': '#ff69b4', 'Male': '#1e90ff'}  # pink & blue

# Metrics to plot
metrics = [
    ('Body Mass (g)',      'Body Mass (g)'),
    ('Culmen Length (mm)', 'Culmen Length (mm)'),
    ('Culmen Depth (mm)',  'Culmen Depth (mm)'),
    ('Flipper Length (mm)','Flipper Length (mm)')
]

# Create a 4×1 figure
fig, axes = plt.subplots(4, 1, figsize=(10, 18), sharex=False)

def plot_metric(ax, metric_col, metric_label):
    positions = []
    island_centers = []
    pos = 1.0

    for island in islands:
        island_data = df_adelie[df_adelie['Island'] == island]

        isl_pos = []

        for sex in sex_order:
            group = island_data[island_data['Sex'] == sex][metric_col]

            if group.empty:
                continue

            colored_boxplot(ax, group, pos, sex_colors[sex])
            isl_pos.append(pos)
            pos += 0.4  # spacing between sexes

        if isl_pos:
            island_centers.append(np.mean(isl_pos))
            pos += 0.6  # spacing between islands

    # Labels and title
    ax.set_ylabel(metric_label)
    ax.set_xticks(island_centers)
    ax.set_xticklabels(islands)


# ---- Plot all 4 metrics ----
for ax, (col, label) in zip(axes, metrics):
    plot_metric(ax, col, label)

# Global title
fig.suptitle("Adelie Penguins: Morphological Metrics by Island and Sex", fontsize=16, y=0.92)

# Shared x-label
axes[-1].set_xlabel("Island")

# Legend (female/male)
handles = [
    plt.Rectangle((0, 0), 1, 1, facecolor=sex_colors['Female'], edgecolor='black'),
    plt.Rectangle((0, 0), 1, 1, facecolor=sex_colors['Male'], edgecolor='black')
]
fig.legend(handles, ['Female', 'Male'], loc='upper right')

plt.tight_layout(rect=[0, 0, 0.88, 0.9])
plt.show()

# Save the figure
fig.savefig("adelie_4_metrics_by_island_sex.svg", format="svg")

# # Plot Adeline Against Other Penguins
islands = sorted(df_plot['Island'].unique())
sex_order = ['Female', 'Male']
sex_colors = {'Female': '#ff69b4', 'Male': '#1e90ff'}  # pink & blue

fig, axes = plt.subplots(1, 2, figsize=(6 * 2, 5), sharey=True)

# Force all subplots to draw their own y-axis labels
for ax in axes:
    ax.tick_params(axis='y', labelleft=True)

for ax, island in zip(axes, islands):
    island_data = df_plot[df_plot['Island'] == island]
    species_list = sorted(island_data['Species'].unique())

    positions = []
    species_centers = []
    pos = 1.0

    for species in species_list:
        species_data = island_data[island_data['Species'] == species]

        species_pos = []

        for sex in sex_order:
            group = species_data[species_data['Sex'] == sex]['Body Mass (g)']

            if group.empty:
                continue

            colored_boxplot(ax, group, pos, sex_colors[sex])

            species_pos.append(pos)
            pos += 0.4  # spacing between sexes

        if species_pos:
            species_centers.append(np.mean(species_pos))
            pos += 0.6  # spacing between species

    # Axis labels
    ax.set_xticks(species_centers)
    ax.set_xticklabels(species_list, rotation=15, ha='right')
    ax.set_title(f"Body Mass by Species and Sex\n{island}")
    ax.set_xlabel("Species")
    ax.set_ylabel("Body Mass (g)")

# Legend for colors
handles = [
    plt.Rectangle((0, 0), 1, 1, facecolor=sex_colors['Female'], edgecolor='black'),
    plt.Rectangle((0, 0), 1, 1, facecolor=sex_colors['Male'], edgecolor='black')
]
plt.legend(handles, ['Female', 'Male'], loc='upper left', bbox_to_anchor=(1.02, 1.0))

plt.tight_layout()
plt.show()

# Save the figure
fig.savefig("body_mass_by_species_island_sex.svg", format="svg")

# Plot Adeline Against Other Penguins
islands = sorted(df_plot['Island'].unique())
sex_order = ['Female', 'Male']
sex_colors = {'Female': '#ff69b4', 'Male': '#1e90ff'}  # pink & blue

fig, axes = plt.subplots(1, 2, figsize=(6 * 2, 5), sharey=True)

# Force all subplots to draw their own y-axis labels
for ax in axes:
    ax.tick_params(axis='y', labelleft=True)

for ax, island in zip(axes, islands):
    island_data = df_plot[df_plot['Island'] == island]
    species_list = sorted(island_data['Species'].unique())

    positions = []
    species_centers = []
    pos = 1.0

    for species in species_list:
        species_data = island_data[island_data['Species'] == species]

        species_pos = []

        for sex in sex_order:
            group = species_data[species_data['Sex'] == sex]['Culmen Length (mm)']

            if group.empty:
                continue

            colored_boxplot(ax, group, pos, sex_colors[sex])

            species_pos.append(pos)
            pos += 0.4  # spacing between sexes

        if species_pos:
            species_centers.append(np.mean(species_pos))
            pos += 0.6  # spacing between species

    # Axis labels
    ax.set_xticks(species_centers)
    ax.set_xticklabels(species_list, rotation=15, ha='right')
    ax.set_title(f"Culmen Length by Species and Sex\n{island}")
    ax.set_xlabel("Species")
    ax.set_ylabel("Culmen Length (mm)")

# Legend for colors
handles = [
    plt.Rectangle((0, 0), 1, 1, facecolor=sex_colors['Female'], edgecolor='black'),
    plt.Rectangle((0, 0), 1, 1, facecolor=sex_colors['Male'], edgecolor='black')
]
plt.legend(handles, ['Female', 'Male'], loc='upper left', bbox_to_anchor=(1.02, 1.0))

plt.tight_layout()
plt.show()

# Save the figure
fig.savefig("culmen_length_by_species_island_sex.svg", format="svg")

# Plot Adeline Against Other Penguins
islands = sorted(df_plot['Island'].unique())
sex_order = ['Female', 'Male']
sex_colors = {'Female': '#ff69b4', 'Male': '#1e90ff'}  # pink & blue

fig, axes = plt.subplots(1, 2, figsize=(6 * 2, 5), sharey=True)

# Force all subplots to draw their own y-axis labels
for ax in axes:
    ax.tick_params(axis='y', labelleft=True)

for ax, island in zip(axes, islands):
    island_data = df_plot[df_plot['Island'] == island]
    species_list = sorted(island_data['Species'].unique())

    positions = []
    species_centers = []
    pos = 1.0

    for species in species_list:
        species_data = island_data[island_data['Species'] == species]

        species_pos = []

        for sex in sex_order:
            group = species_data[species_data['Sex'] == sex]['Culmen Depth (mm)']

            if group.empty:
                continue

            colored_boxplot(ax, group, pos, sex_colors[sex])

            species_pos.append(pos)
            pos += 0.4  # spacing between sexes

        if species_pos:
            species_centers.append(np.mean(species_pos))
            pos += 0.6  # spacing between species

    # Axis labels
    ax.set_xticks(species_centers)
    ax.set_xticklabels(species_list, rotation=15, ha='right')
    ax.set_title(f"Culmen Depth by Species and Sex\n{island}")
    ax.set_xlabel("Species")
    ax.set_ylabel("Culmen Depth (mm)")

# Legend for colors
handles = [
    plt.Rectangle((0, 0), 1, 1, facecolor=sex_colors['Female'], edgecolor='black'),
    plt.Rectangle((0, 0), 1, 1, facecolor=sex_colors['Male'], edgecolor='black')
]
plt.legend(handles, ['Female', 'Male'], loc='upper left', bbox_to_anchor=(1.02, 1.0))

plt.tight_layout()
plt.show()

# Save the figure
fig.savefig("culmen_depth_by_species_island_sex.svg", format="svg")

# Plot Adeline Against Other Penguins
islands = sorted(df_plot['Island'].unique())
sex_order = ['Female', 'Male']
sex_colors = {'Female': '#ff69b4', 'Male': '#1e90ff'}  # pink & blue

fig, axes = plt.subplots(1, 2, figsize=(6 * 2, 5), sharey=True)

# Force all subplots to draw their own y-axis labels
for ax in axes:
    ax.tick_params(axis='y', labelleft=True)

for ax, island in zip(axes, islands):
    island_data = df_plot[df_plot['Island'] == island]
    species_list = sorted(island_data['Species'].unique())

    positions = []
    species_centers = []
    pos = 1.0

    for species in species_list:
        species_data = island_data[island_data['Species'] == species]

        species_pos = []

        for sex in sex_order:
            group = species_data[species_data['Sex'] == sex]['Flipper Length (mm)']

            if group.empty:
                continue

            colored_boxplot(ax, group, pos, sex_colors[sex])

            species_pos.append(pos)
            pos += 0.4  # spacing between sexes

        if species_pos:
            species_centers.append(np.mean(species_pos))
            pos += 0.6  # spacing between species

    # Axis labels
    ax.set_xticks(species_centers)
    ax.set_xticklabels(species_list, rotation=15, ha='right')
    ax.set_title(f"Flipper Length by Species and Sex\n{island}")
    ax.set_xlabel("Species")
    ax.set_ylabel("Flipper Length (mm)")

# Legend for colors
handles = [
    plt.Rectangle((0, 0), 1, 1, facecolor=sex_colors['Female'], edgecolor='black'),
    plt.Rectangle((0, 0), 1, 1, facecolor=sex_colors['Male'], edgecolor='black')
]
plt.legend(handles, ['Female', 'Male'], loc='upper left', bbox_to_anchor=(1.02, 1.0))

plt.tight_layout()
plt.show()

# Save the figure
fig.savefig("flipper_length_by_species_island_sex.svg", format="svg")

# Changing Organization of these graphs 2x2 grid of island comparison
metrics = [
    ('Body Mass (g)',      'Body Mass (g)'),
    ('Culmen Length (mm)', 'Culmen Length (mm)'),
    ('Culmen Depth (mm)',  'Culmen Depth (mm)'),
    ('Flipper Length (mm)','Flipper Length (mm)')
]

def plot_island_two_species(df_island, island_name):
    """Make a 2×2 grid for one island with exactly two species."""
    species_list = sorted(df_island['Species'].unique())
    if len(species_list) != 2:
        print(f"Skipping {island_name}: has {len(species_list)} species, not 2.")
        return

    fig, axes = plt.subplots(2, 2, figsize=(10, 8), sharey=False)
    axes = axes.flatten()

    for ax, (col, ylabel) in zip(axes, metrics):
        positions = []
        species_centers = []
        pos = 1.0

        for species in species_list:
            sp = df_island[df_island['Species'] == species]
            sp_pos = []

            for sex in sex_order:
                group = sp[sp['Sex'] == sex][col]
                if group.empty:
                    continue

                colored_boxplot(ax, group, pos, sex_colors[sex])
                sp_pos.append(pos)
                pos += 0.3  # spacing between Female/Male

            if sp_pos:
                species_centers.append(np.mean(sp_pos))
                pos += 0.5  # spacing between species

        ax.set_xticks(species_centers)
        ax.set_xticklabels(species_list, rotation=15, ha='right')
        ax.set_ylabel(ylabel)

    fig.suptitle(f"{island_name} Island: Comparison of {species_list[0]} and {species_list[1]} Penguin Species", y=0.98)

    # Add a single legend for sex colors
    handles = [
        plt.Rectangle((0, 0), 1, 1, facecolor=sex_colors['Female'], edgecolor='black'),
        plt.Rectangle((0, 0), 1, 1, facecolor=sex_colors['Male'], edgecolor='black')
    ]
    fig.legend(handles, ['Female', 'Male'], loc='upper right')

    plt.tight_layout(rect=[0, 0, 0.9, 0.95])
    plt.show()

    # Save the figure
    fig.savefig(f"{island_name.lower()}_two_species_comparison.svg", format="svg")


# --- Generate plots for islands that have exactly two species ---
for island in sorted(df_plot['Island'].unique()):
    df_island = df_plot[df_plot['Island'] == island]
    if df_island['Species'].nunique() == 2:
        plot_island_two_species(df_island, island)