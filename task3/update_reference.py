import pandas as pd

# ------------------------------------------------
# 1. Read the original reference certificate
# ------------------------------------------------

df = pd.read_csv("reference_standard_certificate_original.csv")


# ------------------------------------------------
# 2. Findings from positive control validation
# ------------------------------------------------

findings = {

    25245350: (
        "No major issue",
        "Observed VAF: 33.33%",
        "PASS",
        "No change required"
    ),

    140753336: (
        "No major issue",
        "Observed VAF: 10.84%",
        "PASS",
        "No change required"
    ),

    55191822: (
        "No major issue",
        "Observed VAF: 14.63%",
        "PASS",
        "No change required"
    ),

    179234297: (
        "No major issue",
        "Observed VAF: 24.12%",
        "PASS",
        "No change required"
    ),

    114713909: (
        "No major issue",
        "Observed VAF: 12.91%",
        "PASS",
        "No change required"
    ),

    208248388: (
        "No major issue",
        "Observed VAF: 29.53%",
        "PASS",
        "No change required"
    ),

    55181378: (
        "Original VAF threshold was too high",
        "Observed VAF: 5.33%",
        "PASS at proposed 5% threshold",
        "Use the proposed 5% threshold after further validation"
    ),

    104780214: (
        "Original VAF threshold was too high",
        "Observed VAF: 6.10%",
        "PASS at proposed 5% threshold",
        "Use the proposed 5% threshold after further validation"
    ),

    179218303: (
        "Original VAF threshold was too high",
        "Observed VAF: 7.57%",
        "PASS at proposed 5% threshold",
        "Use the proposed 5% threshold after further validation"
    ),

    55599321: (
        "Certified position is outside the supplied KIT panel region",
        "Mutation not found in positive control; position does not match KIT target region",
        "NOT DETECTED",
        "Check the certificate position and panel design"
    )
}


# ------------------------------------------------
# 3. Check whether all certificate positions exist
# ------------------------------------------------

df["pos_grch38"] = df["pos_grch38"].astype(int)

missing_positions = set(df["pos_grch38"]) - set(findings.keys())

if missing_positions:
    raise ValueError(
        f"Findings are missing for positions: {missing_positions}"
    )


# ------------------------------------------------
# 4. Add findings to the certificate
# ------------------------------------------------

updated_findings = df["pos_grch38"].map(findings)

df[
    ["issue", "evidence", "decision", "recommended_action"]
] = pd.DataFrame(
    updated_findings.tolist(),
    index=df.index
)


# ------------------------------------------------
# 5. Save updated certificate separately
# ------------------------------------------------

output_file = "reference_standard_certificate.csv"

df.to_csv(output_file, index=False)


# ------------------------------------------------
# 6. Display results
# ------------------------------------------------

print("Reference certificate updated successfully!")

print("\nUpdated reference certificate:")

print(df.to_string(index=False))

print("\nOutput file created:")
print(output_file)

print("\nOriginal certificate was not modified.")
