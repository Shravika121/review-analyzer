import os
from scraper import get_reviews
from preprocess import clean_text, chunk_text
from llm import summarize_review
import pandas as pd
import time

def main():
    url = input("Enter product URL: ")

    print("\n🔍 Scraping reviews...")
    reviews = get_reviews(url)

    if not reviews:
        print("❌ No reviews found.")
        return

    print(f"✅ Found {len(reviews)} review(s).\n")

    results = []

    print("\n🤖 Processing with LLM...\n")

    for i, r in enumerate(reviews):
        print(f"Processing review {i+1}/{len(reviews)}")

        clean = clean_text(r["review"])

        chunks = chunk_text(clean)

        summaries = []
        for chunk in chunks:
            summary = summarize_review(chunk)
            summaries.append(summary)

            time.sleep(1)

        final_summary = " ".join(summaries).strip()

        print(f"\n📝 Review {i+1}/{len(reviews)} summary:")
        print(final_summary)

        results.append({
            "review": r["review"],
            "rating": r["rating"],
            "summary": final_summary
        })

    df = pd.DataFrame(results)

    os.makedirs("output", exist_ok=True)
    df.to_csv("output/reviews.csv", index=False)

    print("\n✅ Done! Data saved to output/reviews.csv")

if __name__ == "__main__":
    main()
