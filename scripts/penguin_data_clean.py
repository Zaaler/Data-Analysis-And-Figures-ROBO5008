#! /usr/bin/env python3

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats
from scipy.stats import zscore

df = pd.read_csv("../penguins_raw.csv", delimiter=",")

df_cleaned = df.copy()

df_cleaned['Measurement ID'] = range(1, len(df_cleaned) + 1)

# Standardization of column names
df_cleaned['Species'] = df_cleaned['Species'].str.strip().str.title()
df_cleaned['Species'] = df_cleaned['Species'].astype('category')
df_cleaned['Region'] = df_cleaned['Region'].str.strip().str.title()
df_cleaned['Region'] = df_cleaned['Region'].astype('category')
df_cleaned['Island'] = df_cleaned['Island'].str.strip().str.title()
df_cleaned['Island'] = df_cleaned['Island'].astype('category')
df_cleaned['Stage'] = df_cleaned['Stage'].str.strip().str.title()
df_cleaned['Stage'] = df_cleaned['Stage'].astype('category')
df_cleaned['Clutch Completion'] = df_cleaned['Clutch Completion'].str.strip().str.title()
df_cleaned['Clutch Completion'] = df_cleaned['Clutch Completion'].astype('category')
df_cleaned['Sex'] = df_cleaned['Sex'].str.strip().str.title()
df_cleaned['Sex'] = df_cleaned['Sex'].astype('category')

print("Standardization of Categorical Variables:")
print("Unique Species:", df_cleaned['Species'].unique())
print("Unique Region:", df_cleaned['Region'].unique())
print("Unique Island:", df_cleaned['Island'].unique())
print("Unique Stage:", df_cleaned['Stage'].unique())
print("Unique Clutch Completion:", df_cleaned['Clutch Completion'].unique())
print("Unique Sex:", df_cleaned['Sex'].unique())
print()

print(f"Remove the rows with missing values:")
before_rows = len(df_cleaned)
# Remove rows with missing values for relevant columns
df_cleaned = df_cleaned.dropna(subset=[
    'Sex', 'Body Mass (g)', 'Culmen Length (mm)', 
    'Culmen Depth (mm)', 'Flipper Length (mm)',
    'Delta 15 N (o/oo)', 'Delta 13 C (o/oo)'
])
after_rows = len(df_cleaned)

print(f"Rows removed due to NA: {before_rows - after_rows}")
print("Unique Sex:", df_cleaned['Sex'].unique())

df_cleaned = df_cleaned.sort_values(by=['Species', 'Sex', 'Island', 'Body Mass (g)'])

# Columns to test
phys_cols = ['Body Mass (g)', 'Culmen Length (mm)', 'Culmen Depth (mm)', 'Flipper Length (mm)']

# --- Correlations for Delta 15N ---
correlation_results_N = {
    col: stats.pearsonr(df_cleaned[col], df_cleaned['Delta 15 N (o/oo)'])
    for col in phys_cols
}

# --- Correlations for Delta 13C ---
correlation_results_C = {
    col: stats.pearsonr(df_cleaned[col], df_cleaned['Delta 13 C (o/oo)'])
    for col in phys_cols
}

print("\nCORRELATION RESULTS: Between physical attributes and Delta 15 N (o/oo):")
for attribute, (corr, p) in correlation_results_N.items():
    print(f"{attribute}: Correlation = {corr:.4f}, P-value = {p:.4e}")

print("\nCORRELATION RESULTS: Between physical attributes and Delta 13 C (o/oo):")
for attribute, (corr, p) in correlation_results_C.items():
    print(f"{attribute}: Correlation = {corr:.4f}, P-value = {p:.4e}")

# Columns to inspect
numeric_cols = [
    'Body Mass (g)',
    'Culmen Length (mm)',
    'Culmen Depth (mm)',
    'Flipper Length (mm)',
    'Delta 15 N (o/oo)',
    'Delta 13 C (o/oo)'
]

df_with_zscores = df_cleaned.copy()
for col in numeric_cols:
    z_col = f"z_{col}"
    df_with_zscores[z_col] = df_with_zscores.groupby(['Species', 'Island', 'Sex'], observed=True)[col].transform(zscore)

# --- Outlier detection by Species, Island, and Sex using Tukey + z-score ---
species_island_sex_outliers = {}

for col in numeric_cols:
    species_island_sex_outliers[col] = pd.DataFrame()
    z_col = f"z_{col}"

    # Loop through combinations of Species, Island, and Sex
    for species in df_with_zscores['Species'].unique():
        for island in df_with_zscores['Island'].unique():
            for sex in df_with_zscores['Sex'].unique():

                group = df_with_zscores[
                    (df_with_zscores['Species'] == species) &
                    (df_with_zscores['Island'] == island) &
                    (df_with_zscores['Sex'] == sex)
                ]

                if group.empty:
                    continue

                Q1 = group[col].quantile(0.25)
                Q3 = group[col].quantile(0.75)
                IQR = Q3 - Q1
                lower = Q1 - 1.5 * IQR
                upper = Q3 + 1.5 * IQR

                # Tukey (IQR) mask
                tukey_mask = (group[col] < lower) | (group[col] > upper)
                # z-score mask
                z_mask = group[z_col].abs() > 3
                # Final combined mask: Tukey AND extreme z-score
                combined_mask = tukey_mask & z_mask

                # Include Individual ID and z-score in the outlier output
                group_outliers = group.loc[combined_mask, [
                    'Measurement ID', 'Species', 'Island', 'Sex', col, z_col
                ]]

                species_island_sex_outliers[col] = pd.concat(
                    [species_island_sex_outliers[col], group_outliers],
                    ignore_index=True
                )

print("\nOutliers detected by Species × Island × Sex (Tukey + z-score):")
for col, df_out in species_island_sex_outliers.items():
    print(f"\n{col}:\n{df_out.to_string(index=False)}")

# Collect all outlier Measurement IDs across all variables
outlier_ids = set()

for col, df_out in species_island_sex_outliers.items():
    if not df_out.empty:
        outlier_ids.update(df_out['Measurement ID'].tolist())

print("Outlier Measurement IDs:", outlier_ids)

before_rows = len(df_cleaned)
# df_no_outliers = df_cleaned[~df_cleaned['Measurement ID'].isin(outlier_ids)]
df_no_outliers = df_cleaned.copy()
after_rows = len(df_no_outliers)
print(f"Rows removed due to Outliers: {before_rows - after_rows}")
# Save cleaned dataset
df_no_outliers.to_csv("penguins_cleaned.csv", index=False)