import os
import pandas as pd
from googleapiclient.discovery import build
from dotenv import load_dotenv

# Load .env
load_dotenv()
API_KEY = os.getenv("GOOGLE_API_KEY")
CX_ID = os.getenv("GOOGLE_CX_ID")

keywords = ["smart fan", "Atomberg smart fan", "Havells smart fan", "Crompton smart fan"]
brands = ["Atomberg", "Havells", "Crompton"]
N_RESULTS = 10

os.makedirs("data", exist_ok=True)

def fetch_google_results(service, query, num_results=10):
    results = []
    res = service.cse().list(q=query, cx=CX_ID, num=num_results).execute()
    for item in res.get("items", []):
        title = item.get("title", "")
        snippet = item.get("snippet", "")
        url = item.get("link", "")
        results.append({
            "Keyword": query,
            "Title": title,
            "Snippet": snippet,
            "URL": url
        })
    return results

service = build("customsearch", "v1", developerKey=API_KEY)
all_results = []
for kw in keywords:
    all_results.extend(fetch_google_results(service, kw, N_RESULTS))

def identify_brand(text, brand_list):
    text_lower = text.lower()
    for brand in brand_list:
        if brand.lower() in text_lower:
            return brand
    return "Other"

for res in all_results:
    res["Brand"] = identify_brand(res["Title"] + " " + res["Snippet"], brands)
    res["Sentiment"] = "neutral"
    res["Sentiment_Label"] = "Neutral"

df = pd.DataFrame(all_results)
df.to_csv("data/google_results.csv", index=False)
print("✅ Step 1 complete: google_results.csv saved in data/")
