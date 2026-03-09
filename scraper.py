import asyncio
import json
import os
import requests
from playwright.async_api import async_playwright
from utils import clean_title, convert_to_mm, convert_to_g

class Scraper1688:
    def __init__(self, headless=True):
        self.headless = headless
        self.base_dir = "1688_products"
        os.makedirs(self.base_dir, exist_ok=True)

    async def search_products(self, keyword, limit=5):
        """Search for products and return a list of URLs."""
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=self.headless)
            context = await browser.new_context(user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36")
            page = await context.new_page()
            
            search_url = f"https://s.1688.com/selloffer/offer_search.htm?keywords={keyword}"
            print(f"Searching for: {keyword}")
            await page.goto(search_url, wait_until="networkidle")
            
            # Wait for results and extract URLs
            selectors = ['.search-offer-item', '.sm-offer-item', '.offer-item']
            items = []
            for sel in selectors:
                try:
                    await page.wait_for_selector(sel, timeout=5000)
                    items = await page.query_selector_all(sel)
                    if items: 
                        print(f"Found items using selector: {sel}")
                        break
                except: continue
            
            urls = []
            for item in items[:limit]:
                # Check if item itself is <a> or has an <a>
                href = await item.get_attribute('href')
                if not href:
                    link_el = await item.query_selector('a')
                    if link_el: href = await link_el.get_attribute('href')
                
                if href:
                    if not href.startswith('http'):
                        href = 'https:' + href
                    if 'detail.1688.com' in href:
                        urls.append(href)
            
            await browser.close()
            return urls

    async def scrape_product_detail(self, url):
        """Scrape details and images from a single product page."""
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=self.headless)
            context = await browser.new_context(user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36")
            page = await context.new_page()
            
            print(f"Scraping: {url}")
            await page.goto(url, wait_until="networkidle")
            
            # Extract basic info with fallbacks
            title = "Unknown Product"
            title_selectors = ['meta[property="og:title"]', '.d-title', 'h1', '.title-text']
            for sel in title_selectors:
                try:
                    t = await page.get_attribute(sel, 'content') if 'meta' in sel else await page.inner_text(sel)
                    if t: 
                        title = clean_title(t)
                        break
                except: continue
            
            # Extract price with fallbacks
            price = "N/A"
            price_selectors = ['.price-num', '.value', '.price-text']
            for sel in price_selectors:
                try:
                    p = await page.inner_text(sel)
                    if p:
                        price = p.strip()
                        break
                except: continue
            
            # Extract attributes
            attributes = {}
            attr_rows = await page.query_selector_all('.prop-item, .attribute-item')
            for row in attr_rows:
                try:
                    name = await row.query_selector('.prop-name, .attribute-name')
                    val = await row.query_selector('.prop-value, .attribute-value')
                    if name and val:
                        attributes[(await name.inner_text()).strip()] = (await val.inner_text()).strip()
                except: continue

            # Logistics for Ozon
            weight_raw = attributes.get('单位重量', attributes.get('重量', '0'))
            # Dimensions often in '产品规格' or individual props
            dim_raw = attributes.get('外箱尺寸', attributes.get('尺寸', '0'))
            
            # Image extraction
            image_urls = []
            img_els = await page.query_selector_all('.tab-trigger img')
            for img in img_els:
                src = await img.get_attribute('src')
                if src:
                    src = src.replace('.60x60', '.400x400') # Get larger version
                    if not src.startswith('http'): src = 'https:' + src
                    image_urls.append(src)

            product_id = url.split('/')[-1].split('.')[0]
            product_data = {
                "id": product_id,
                "title": title,
                "price": await page.inner_text('.price-num') if await page.query_selector('.price-num') else "N/A",
                "weight_g": convert_to_g(weight_raw),
                "dimensions_mm": {
                    "raw": dim_raw,
                    "val": convert_to_mm(dim_raw) # Simplified for MVP, Ozon needs L/W/H
                },
                "images": image_urls,
                "attributes": attributes,
                "url": url
            }
            
            # Download images
            self.download_images(product_id, image_urls)
            
            await browser.close()
            return product_data

    def download_images(self, product_id, urls):
        folder = os.path.join(self.base_dir, product_id, "images")
        os.makedirs(folder, exist_ok=True)
        for i, url in enumerate(urls[:5]): # Limit to 5 images for MVP
            try:
                res = requests.get(url, timeout=10)
                if res.status_code == 200:
                    with open(os.path.join(folder, f"img_{i}.jpg"), 'wb') as f:
                        f.write(res.content)
            except: pass

async def main():
    scraper = Scraper1688(headless=False)
    urls = await scraper.search_products("猫玩具", limit=2)
    for url in urls:
        data = await scraper.scrape_product_detail(url)
        print(f"Completed: {data['title']}")

if __name__ == "__main__":
    asyncio.run(main())
