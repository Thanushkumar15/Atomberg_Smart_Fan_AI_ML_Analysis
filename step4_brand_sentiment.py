import os
import pandas as pd
import matplotlib.pyplot as plt

os.makedirs("outputs", exist_ok=True)
df = pd.read_csv("data/sentiment_results_cleaned.csv")

sentiment_order = ["Positive", "Neutral", "Negative"]
brand_sentiment = df.groupby(["Brand", "Sentiment_Label"]).size().unstack(fill_value=0)
brand_sentiment = brand_sentiment.reindex(columns=sentiment_order, fill_value=0)
brand_sentiment.to_csv("outputs/brand_sentiment_analysis.csv")

brand_sentiment.plot(kind="bar", stacked=True, title="Brand-wise Sentiment Analysis")
plt.xlabel("Brand")
plt.ylabel("Number of Mentions")
plt.legend(title="Sentiment")
plt.tight_layout()
plt.savefig("outputs/brand_sentiment_analysis.png")
plt.close()
print("✅ Step 4 complete: brand sentiment analysis saved in outputs/")
