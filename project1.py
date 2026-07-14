import pandas as pd

# Load dataset
df = pd.read_excel("ecommerce_data.xlsx")

# Display first 5 rows
print("First 5 rows:")
print(df.head())

# Dataset information
print("\nDataset Info:")
print(df.info())

# Missing values
print("\nMissing Values:")
print(df.isnull().sum())
# Fill missing values in CouponCode
df["CouponCode"] = df["CouponCode"].fillna("No Coupon")

# Check again
print(df.isnull().sum())
print(df.describe())
# Outlier Detection using IQR

Q1 = df["TotalPrice"].quantile(0.25)
Q3 = df["TotalPrice"].quantile(0.75)
IQR = Q3 - Q1

lower_bound = Q1 - (1.5 * IQR)
upper_bound = Q3 + (1.5 * IQR)

outliers = df[(df["TotalPrice"] < lower_bound) | (df["TotalPrice"] > upper_bound)]

print("Number of Outliers:", len(outliers))

# Feature 1: Price per Item
df["PricePerItem"] = df["TotalPrice"] / df["Quantity"]

# Feature 2: Has Coupon
df["HasCoupon"] = df["CouponCode"].apply(lambda x: 0 if x == "No Coupon" else 1)

# Feature 3: Order Year
df["OrderYear"] = df["Date"].dt.year

# Show new columns
print(df[["PricePerItem", "HasCoupon", "OrderYear"]].head())

import matplotlib.pyplot as plt

# Total Price Histogram
plt.figure(figsize=(8,5))
plt.hist(df["TotalPrice"], bins=20)
plt.title("Distribution of Total Price")
plt.xlabel("Total Price")
plt.ylabel("Frequency")
plt.show()

# Payment Method Count
plt.figure(figsize=(8,5))
df["PaymentMethod"].value_counts().plot(kind="bar")
plt.title("Payment Methods")
plt.xlabel("Payment Method")
plt.ylabel("Number of Orders")
plt.show()

# Save cleaned dataset
df.to_excel("Cleaned_Ecommerce_Data.xlsx", index=False)

print("Cleaned dataset saved successfully!")


# Check duplicate rows
print("Duplicate Rows:", df.duplicated().sum())

# Save cleaned dataset
df.to_excel("Cleaned_Ecommerce_Data.xlsx", index=False)

print("Project 1 Completed Successfully!")