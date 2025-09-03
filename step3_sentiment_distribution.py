import os
import pandas as pd
import matplotlib.pyplot as plt
from textblob import TextBlob

os.makedirs("outputs", exist_ok=True)
df = pd.read_csv("data/sentiment_results_cleaned.csv")

def get_sentiment_label(text):
    polarity = TextBlob(text).sentiment.polarity
    if polarity > 0.1:
        return "Positive"
    elif polarity < -0.1:
        return "Negative"
    else:
        return "Neutral"

df['Sentiment_Label'] = (df['Title'] + " " + df['Snippet']).apply(get_sentiment_label)
df.to_csv("data/sentiment_results_cleaned.csv", index=False)

sentiment_order = ["Positive", "Neutral", "Negative"]
distribution = df["Sentiment_Label"].value_counts().reindex(sentiment_order, fill_value=0)
distribution.to_csv("outputs/sentiment_distribution.csv")

distribution.plot(kind="bar", title="Sentiment Distribution")
plt.xlabel("Sentiment")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig("outputs/sentiment_distribution.png")
plt.close()
print("✅ Step 3 complete: sentiment distribution saved in outputs/")
