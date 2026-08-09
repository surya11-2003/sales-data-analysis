import pandas as pd
from pathlib import Path

# -----------------------------
# 1. File paths
# -----------------------------
base = Path(__file__).resolve().parent.parent

input_file = base / "data" / "sales_data.csv"
output_file = base / "cleaned_data" / "sales_cleaned.csv"

# -----------------------------
# 2. Load data
# -----------------------------
df = pd.read_csv(input_file)

print("Original data:", df.shape)

# -----------------------------
# 3. Basic cleaning
# -----------------------------
df.columns = df.columns.str.strip()

# Remove duplicate orders
df.drop_duplicates(subset="Order ID", inplace=True)

# Clean text columns
text_cols = df.select_dtypes(include="object").columns
df[text_cols] = df[text_cols].apply(lambda x: x.str.strip())

# -----------------------------
# 4. Date columns
# -----------------------------
df["Order Date"] = pd.to_datetime(df["Order Date"])

df["Year"] = df["Order Date"].dt.year
df["Quarter"] = "Q" + df["Order Date"].dt.quarter.astype(str)
df["Month Number"] = df["Order Date"].dt.month
df["Month"] = df["Order Date"].dt.month_name()
df["Year-Month"] = df["Order Date"].dt.to_period("M").astype(str)

# -----------------------------
# 5. Numeric columns
# -----------------------------
for col in ["Quantity", "Sales", "Discount", "Profit"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# -----------------------------
# 6. Profit Margin
# -----------------------------
df["Profit Margin"] = (
    df["Profit"] / df["Sales"].replace(0, pd.NA)
) * 100

# -----------------------------
# 7. Save cleaned data
# -----------------------------
output_file.parent.mkdir(exist_ok=True)

df.to_csv(output_file, index=False)

print("Cleaning completed!")
print("Final data:", df.shape)
print("Saved to:", output_file)