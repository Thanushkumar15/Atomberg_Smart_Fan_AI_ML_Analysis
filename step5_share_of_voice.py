import os
import pandas as pd
import matplotlib.pyplot as plt

os.makedirs("outputs", exist_ok=True)
df = pd.read_csv("data/sentiment_results_cleaned.csv")

sov = df["Brand"].value_counts(normalize=True) * 100
sov_df = pd.DataFrame({"Brand": sov.index, "SoV (%)": sov.values})
sov_df.to_csv("outputs/brand_share_of_voice.csv", index=False)
print("Share of Voice Table:\n", sov_df)

sov.plot(kind="pie", autopct='%1.1f%%', title="Share of Voice")
plt.ylabel("")
plt.tight_layout()
plt.savefig("outputs/brand_share_of_voice.png")
plt.close()
print("✅ Step 5 complete: share of voice saved in outputs/")
