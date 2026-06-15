# ==========================================================
# INSTAGRAM ENGAGEMENT ANALYSIS PROJECT
# ==========================================================

# Install (if needed)
!pip install wordcloud

# ==========================================================
# IMPORT LIBRARIES
# ==========================================================

import pandas as pd
import numpy as np

import matplotlib.pyplot as plt
import seaborn as sns

from wordcloud import WordCloud

import warnings
warnings.filterwarnings('ignore')

# ==========================================================
# LOAD DATASET
# ==========================================================

df = pd.read_csv('instagram.csv')

print("Dataset Shape:", df.shape)

df.head()

# ==========================================================
# BASIC INFORMATION
# ==========================================================

print(df.info())

print(df.describe())

# ==========================================================
# MISSING VALUES
# ==========================================================

print(df.isnull().sum())

for col in df.columns:

    if df[col].dtype == 'object':
        df[col].fillna(df[col].mode()[0], inplace=True)

    else:
        df[col].fillna(df[col].median(), inplace=True)

# ==========================================================
# REMOVE DUPLICATES
# ==========================================================

df.drop_duplicates(inplace=True)

print("Shape After Cleaning:", df.shape)

# ==========================================================
# DATE PROCESSING
# ==========================================================

# Replace column name according to dataset

df['Date'] = pd.to_datetime(df['Date'])

df['Year'] = df['Date'].dt.year
df['Month'] = df['Date'].dt.month_name()
df['Day'] = df['Date'].dt.day_name()
df['Hour'] = df['Date'].dt.hour

# ==========================================================
# ENGAGEMENT METRICS
# ==========================================================

# Likes per follower

df['Like_Rate'] = (
    df['Likes'] /
    df['Followers']
) * 100

# Comments per follower

df['Comment_Rate'] = (
    df['Comments'] /
    df['Followers']
) * 100

# Total Engagement

df['Engagement_Rate'] = (
    (df['Likes'] + df['Comments'])
    / df['Followers']
) * 100

print(
    "Average Engagement Rate:",
    round(df['Engagement_Rate'].mean(),2)
)

# ==========================================================
# BEST POSTING DAY
# ==========================================================

day_perf = df.groupby(
    'Day'
)['Engagement_Rate'].mean()

plt.figure(figsize=(10,5))

sns.barplot(
    x=day_perf.index,
    y=day_perf.values
)

plt.xticks(rotation=45)

plt.title(
    "Average Engagement by Day"
)

plt.show()

# ==========================================================
# BEST POSTING HOUR
# ==========================================================

hour_perf = df.groupby(
    'Hour'
)['Engagement_Rate'].mean()

plt.figure(figsize=(10,5))

sns.lineplot(
    x=hour_perf.index,
    y=hour_perf.values,
    marker='o'
)

plt.title(
    "Best Posting Hour"
)

plt.xlabel("Hour")

plt.ylabel("Engagement Rate")

plt.show()

# ==========================================================
# CONTENT TYPE ANALYSIS
# ==========================================================

# Replace column name if different

content_perf = df.groupby(
    'Content_Type'
)['Engagement_Rate'].mean()

plt.figure(figsize=(8,5))

sns.barplot(
    x=content_perf.index,
    y=content_perf.values
)

plt.title(
    "Content Type Performance"
)

plt.xticks(rotation=30)

plt.show()

# ==========================================================
# TOP POSTS
# ==========================================================

top_posts = df.sort_values(
    by='Engagement_Rate',
    ascending=False
)

print(
    top_posts.head(10)
)

# ==========================================================
# FOLLOWER GROWTH TREND
# ==========================================================

plt.figure(figsize=(10,5))

plt.plot(
    df['Followers']
)

plt.title(
    "Follower Growth Trend"
)

plt.xlabel("Posts")

plt.ylabel("Followers")

plt.show()

# ==========================================================
# HASHTAG ANALYSIS
# ==========================================================

if 'Hashtags' in df.columns:

    hashtag_text = " ".join(
        df['Hashtags'].astype(str)
    )

    wordcloud = WordCloud(
        width=1000,
        height=500,
        background_color='white'
    ).generate(hashtag_text)

    plt.figure(figsize=(12,6))

    plt.imshow(wordcloud)

    plt.axis('off')

    plt.title(
        "Popular Hashtags WordCloud"
    )

    plt.show()

# ==========================================================
# LIKES DISTRIBUTION
# ==========================================================

plt.figure(figsize=(8,5))

sns.histplot(
    df['Likes'],
    bins=20,
    kde=True
)

plt.title(
    "Likes Distribution"
)

plt.show()

# ==========================================================
# COMMENTS DISTRIBUTION
# ==========================================================

plt.figure(figsize=(8,5))

sns.histplot(
    df['Comments'],
    bins=20,
    kde=True
)

plt.title(
    "Comments Distribution"
)

plt.show()

# ==========================================================
# MONTHLY ENGAGEMENT TREND
# ==========================================================

monthly = df.groupby(
    'Month'
)['Engagement_Rate'].mean()

plt.figure(figsize=(10,5))

sns.barplot(
    x=monthly.index,
    y=monthly.values
)

plt.xticks(rotation=45)

plt.title(
    "Monthly Engagement Trend"
)

plt.show()

# ==========================================================
# HEATMAP
# ==========================================================

numeric_cols = df.select_dtypes(
    include=np.number
)

plt.figure(figsize=(10,8))

sns.heatmap(
    numeric_cols.corr(),
    annot=True,
    cmap='coolwarm'
)

plt.title(
    "Correlation Heatmap"
)

plt.show()

# ==========================================================
# SAVE CLEANED DATASET
# ==========================================================

df.to_csv(
    "instagram_cleaned.csv",
    index=False
)

print(
    "Cleaned dataset saved successfully!"
)

# ==========================================================
# BUSINESS INSIGHTS
# ==========================================================

print("\n----- KEY INSIGHTS -----")

print("1. Best posting days identified.")
print("2. Best posting hours identified.")
print("3. Highest-performing content types found.")
print("4. Most popular hashtags extracted.")
print("5. Follower growth trends analyzed.")

# ==========================================================
# ALFIDO TECH RECOMMENDATIONS
# ==========================================================

print("\n----- ALFIDO TECH STRATEGIES -----")

print("1. Focus on reels and educational content.")
print("2. Post during peak engagement hours.")
print("3. Use high-performing hashtags.")
print("4. Maintain a consistent content calendar.")
print("5. Increase audience interaction through comments and polls.")