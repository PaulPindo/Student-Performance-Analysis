import pandas as pd
import numpy as np

data = {
    "Post_ID": [901, 902, 903, 904, 905, 906, 907, 908, 909, 910],
    "Platform": ["Instagram", "Facebook", "YouTube", "Instagram",
                 "Facebook", "YouTube", "Instagram", "Facebook",
                 "YouTube", "Instagram"],
    "Content_Type": ["Image", "Video", "Video", "Reel", "Image",
                     "Shorts", "Reel", "Video", "Video", "Image"],
    "Likes": [500, 300, 1000, 800, 250, 1500, 900, 400, 1200, 600],
    "Comments": [50, 30, 100, 80, 25, 150, 90, 40, 120, 60],
    "Shares": [40, 20, 150, 100, 15, 200, 120, 30, 180, 50],
    "Views": [5000, 3000, 20000, 10000, 2500,
              30000, 12000, 4000, 25000, 6000],
    "Followers_Gained": [50, 20, 200, 100, 15,
                         250, 120, 30, 220, 60]
}

df = pd.DataFrame(data)

print("\n===== SOCIAL MEDIA DATASET =====")
print(df)

df["Engagement"] = df["Likes"] + df["Comments"] + df["Shares"]

df["Engagement_Rate"] = (
    df["Engagement"] / df["Views"]
) * 100

print("\n===== DATASET INFORMATION =====")
print("Total Posts:", len(df))
print("Rows and Columns:", df.shape)
print("Column Names:", df.columns.tolist())

print("\n===== SOCIAL MEDIA ANALYSIS =====")
print("Total Likes:", df["Likes"].sum())
print("Total Comments:", df["Comments"].sum())
print("Total Shares:", df["Shares"].sum())
print("Total Views:", df["Views"].sum())
print("Total Followers Gained:", df["Followers_Gained"].sum())

print("\n===== ENGAGEMENT ANALYSIS =====")
print("Total Engagement:", df["Engagement"].sum())
print("Average Engagement:", df["Engagement"].mean())
print("Average Engagement Rate:", df["Engagement_Rate"].mean())

print("\n===== PLATFORM-WISE POST COUNT =====")
print(df["Platform"].value_counts())

print("\n===== PLATFORM-WISE TOTAL VIEWS =====")
print(df.groupby("Platform")["Views"].sum())

print("\n===== PLATFORM-WISE ENGAGEMENT =====")
print(df.groupby("Platform")["Engagement"].sum())

print("\n===== CONTENT TYPE ANALYSIS =====")
print(df.groupby("Content_Type")["Views"].sum())

print("\n===== TOP 3 POSTS BY VIEWS =====")
print(df.nlargest(3, "Views")[["Post_ID", "Platform", "Views"]])

print("\n===== TOP 3 POSTS BY ENGAGEMENT =====")
print(df.nlargest(3, "Engagement")[
    ["Post_ID", "Platform", "Engagement"]
])

print("\n===== HIGH ENGAGEMENT POSTS =====")
print(df[df["Engagement_Rate"] >= 5][
    ["Post_ID", "Platform", "Engagement_Rate"]
])

print("\n===== LOW ENGAGEMENT POSTS =====")
print(df[df["Engagement_Rate"] < 5][
    ["Post_ID", "Platform", "Engagement_Rate"]
])

df["Performance_Status"] = np.where(
    df["Engagement_Rate"] >= 5,
    "High Performance",
    "Low Performance"
)

print("\n===== POST PERFORMANCE =====")
print(df[["Post_ID", "Engagement_Rate", "Performance_Status"]])

print("\n===== SORTED SOCIAL MEDIA REPORT =====")
print(df.sort_values("Views", ascending=False))

print("\n===== FINAL SOCIAL MEDIA SUMMARY =====")
print("Total Posts:", len(df))
print("Total Views:", df["Views"].sum())
print("Total Engagement:", df["Engagement"].sum())
print("Average Engagement Rate:",
      round(df["Engagement_Rate"].mean(), 2), "%")
print("Most Viewed Platform:",
      df.groupby("Platform")["Views"].sum().idxmax())
print("Best Performing Post:",
      df.loc[df["Engagement"].idxmax(), "Post_ID"])

df.to_excel("(10)Social_Media_Performance_Report.xlsx", index=False)

print("\nExcel Report Generated Successfully!")