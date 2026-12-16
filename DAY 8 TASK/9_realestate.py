import pandas as pd
import numpy as np

data = {
    "Property_ID": [801, 802, 803, 804, 805, 806, 807, 808, 809, 810],
    "Location": ["Chennai", "Madurai", "Trichy", "Coimbatore", "Chennai",
                 "Madurai", "Trichy", "Coimbatore", "Chennai", "Madurai"],
    "Property_Type": ["Apartment", "Villa", "House", "Apartment", "Villa",
                      "House", "Apartment", "Villa", "House", "Apartment"],
    "Bedrooms": [2, 4, 3, 2, 5, 3, 2, 4, 3, 2],
    "Area_Sqft": [1000, 2500, 1800, 1200, 3000,
                  1600, 1100, 2800, 2000, 950],
    "Price": [5000000, 12000000, 7500000, 6000000, 15000000,
              6500000, 5500000, 13000000, 8500000, 4500000]
}

df = pd.DataFrame(data)

print("\n===== REAL ESTATE DATASET =====")
print(df)

df["Price_Per_Sqft"] = df["Price"] / df["Area_Sqft"]

print("\n===== DATASET INFORMATION =====")
print("Total Properties:", len(df))
print("Rows and Columns:", df.shape)
print("Column Names:", df.columns.tolist())

print("\n===== PROPERTY PRICE ANALYSIS =====")
print("Total Property Value:", df["Price"].sum())
print("Average Property Price:", df["Price"].mean())
print("Highest Property Price:", df["Price"].max())
print("Lowest Property Price:", df["Price"].min())

print("\n===== AREA ANALYSIS =====")
print("Average Area:", df["Area_Sqft"].mean())
print("Largest Property:", df["Area_Sqft"].max())
print("Smallest Property:", df["Area_Sqft"].min())

print("\n===== LOCATION-WISE PROPERTY COUNT =====")
print(df["Location"].value_counts())

print("\n===== LOCATION-WISE AVERAGE PRICE =====")
print(df.groupby("Location")["Price"].mean())

print("\n===== PROPERTY TYPE COUNT =====")
print(df["Property_Type"].value_counts())

print("\n===== PROPERTY TYPE-WISE AVERAGE PRICE =====")
print(df.groupby("Property_Type")["Price"].mean())

print("\n===== TOP 3 EXPENSIVE PROPERTIES =====")
print(df.nlargest(3, "Price")[["Location", "Property_Type", "Price"]])

print("\n===== HIGH VALUE PROPERTIES =====")
print(df[df["Price"] >= 10000000][["Location", "Price"]])

print("\n===== LOW VALUE PROPERTIES =====")
print(df[df["Price"] < 6000000][["Location", "Price"]])

df["Price_Category"] = np.where(
    df["Price"] >= 10000000, "Premium", "Affordable"
)

print("\n===== PROPERTY PRICE CATEGORY =====")
print(df[["Location", "Price", "Price_Category"]])

print("\n===== PRICE PER SQUARE FEET =====")
print(df[["Location", "Area_Sqft", "Price_Per_Sqft"]])

print("\n===== SORTED PROPERTY REPORT =====")
print(df.sort_values("Price", ascending=False))

print("\n===== FINAL REAL ESTATE SUMMARY =====")
print("Total Properties:", len(df))
print("Average Property Price:", round(df["Price"].mean(), 2))
print("Average Property Area:", round(df["Area_Sqft"].mean(), 2))
print("Most Expensive Property Location:",
      df.loc[df["Price"].idxmax(), "Location"])
print("Largest Property Location:",
      df.loc[df["Area_Sqft"].idxmax(), "Location"])

df.to_excel("(9)Real_Estate_Report.xlsx", index=False)

print("\nExcel Report Generated Successfully!")