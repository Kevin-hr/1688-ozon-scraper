import asyncio
import argparse
import json
import os
from scraper import Scraper1688

async def run_scraper(keyword=None, url=None, limit=5):
    print(f"--- 1688 to Ozon Scraper (MVP) ---")
    
    scraper = Scraper1688(headless=False)
    urls = []
    
    if url:
        print(f"Target URL: {url}")
        urls = [url]
    elif keyword:
        print(f"Keyword: {keyword}")
        print(f"Limit: {limit}")
        urls = await scraper.search_products(keyword, limit=limit)
    
    if not urls:
        print("No products found or search failed.")
        return

    # 2. Scrape and Save
    results = []
    for i, target in enumerate(urls):
        print(f"Processing ({i+1}/{len(urls)})...")
        try:
            data = await scraper.scrape_product_detail(target)
            results.append(data)
        except Exception as e:
            print(f"Error scraping {target}: {e}")

    # ... rest of the export logic ...
    output_path = os.path.join("1688_products", "ozon_export.json")
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=4, ensure_ascii=False)
    
    print(f"\n✅ Professional Run Completed.")
    print(f"Data saved to: {output_path}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="1688 to Ozon Scraper")
    parser.add_argument("--keyword", type=str, help="Search keyword")
    parser.add_argument("--url", type=str, help="Specific product URL")
    parser.add_argument("--limit", type=int, default=3, help="Number of products")
    args = parser.parse_args()
    
    asyncio.run(run_scraper(keyword=args.keyword, url=args.url, limit=args.limit))
