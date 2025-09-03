import os
import pandas as pd

os.makedirs("data", exist_ok=True)
df = pd.read_csv("data/google_results.csv")

df['Title'] = df['Title'].fillna("")
df['Snippet'] = df['Snippet'].fillna("")
df['Brand'] = df['Brand'].fillna("Other")
df['Sentiment'] = df['Sentiment'].fillna("neutral")
df['Sentiment_Label'] = df['Sentiment_Label'].fillna("Neutral")

df['Title'] = df['Title'].str.strip()
df['Snippet'] = df['Snippet'].str.strip()
df['Brand'] = df['Brand'].str.strip()

df.to_csv("data/sentiment_results_cleaned.csv", index=False)
print("✅ Step 2 complete: sentiment_results_cleaned.csv saved in data/")
