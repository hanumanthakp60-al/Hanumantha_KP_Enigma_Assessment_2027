import pandas as pd

# Load the QC dataset
df = pd.read_csv("qc_table.csv")


# -------------------------------
# 1. Inspect the dataset
# -------------------------------

print("\nDATASET INSPECTION")
print(df.head())
print("Dataset shape:", df.shape)
print("Columns:", df.columns.tolist())
print("\nMissing values:")
print(df.isnull().sum())
print("\nDuplicate sample IDs:")
print(df["sample_id"].duplicated().sum())
print("\nSummary statistics:")
print(df.describe())


# -------------------------------
# 2. Check QC metrics
# -------------------------------

# Check coverage
df["coverage_flag"] = df["mean_coverage_x"].apply(
    lambda x: "FAIL" if x < 100 else "PASS"
)

# Check target coverage
df["target_flag"] = df["pct_target_bases_20x"].apply(
    lambda x: "FAIL" if x < 95 else "PASS"
)

# Check duplication
def check_duplication(value):
    if value <= 20:
        return "PASS"
    elif value <= 30:
        return "NOTE"
    else:
        return "HIGH_DUPLICATION"

df["duplication_flag"] = df["duplication_rate_pct"].apply(
    check_duplication
)

# Check contamination
df["contamination_flag"] = df["contamination_pct"].apply(
    lambda x: "HOLD" if x >= 2 else "PASS"
)

# Check reported and inferred sex
df["sex_flag"] = df.apply(
    lambda row: "MISMATCH"
    if row["reported_sex"] != row["inferred_sex"]
    else "MATCH",
    axis=1
)

# Display QC check results
print("\nQC CHECK RESULTS")
print(df[
    [
        "sample_id",
        "coverage_flag",
        "target_flag",
        "duplication_flag",
        "contamination_flag",
        "sex_flag"
    ]
].to_string(index=False))


# -------------------------------
# 3. Display informational metrics
# -------------------------------

columns = [
    "sample_id",
    "median_insert_size_bp",
    "est_library_size_million",
    "het_hom_ratio",
    "pct_calls_vaf_0.05_0.20"
]

print("\nINFORMATIONAL METRICS")
print(df[columns].to_string(index=False))
