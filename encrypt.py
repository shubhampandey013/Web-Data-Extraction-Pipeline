"""
web data extraction 

task manages:
- static HTML
- javaScript-rendered pages
- image-based data
- normalised output in json

"""

import sys
import json
import pytesseract
from datetime import datetime
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright
from PIL import Image
import requests
from io import BytesIO

# page loading 

def lode(url):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(url, timeout=60000)
        page.wait_for_load_state("networkidle")
        html = page.content()
        images = page.query_selector_all("img")
        img_urls = [img.get_attribute("src") for img in images if img.get_attribute("src")]
        browser.close()
    return html, img_urls


# HTML table extraction

def table(html):
    soup = BeautifulSoup(html, "html.parser")
    tables_data = []

    tables = soup.find_all("table")
    for idx, table in enumerate(tables):
        rows = []
        for tr in table.find_all("tr"):
            cells = [cell.get_text(strip=True) for cell in tr.find_all(["th", "td"])]
            if cells:
                rows.append(cells)
        if rows:
            tables_data.append({
                "table_id": idx + 1,
                "rows": rows
            })

    return tables_data


# image extraction

def etfi(image_urls, base_url):
    ocr_results = []

    for url in image_urls:
        try:
            if url.startswith("//"):
                url = "https:" + url
            elif url.startswith("/"):
                url = base_url.rstrip("/") + url

            response = requests.get(url, timeout=10)
            image = Image.open(BytesIO(response.content))
            text = pytesseract.image_to_string(image)

            if text.strip():
                ocr_results.append({
                    "image_url": url,
                    "extracted_text": text.strip()
                })

        except Exception:
            continue

    return ocr_results


#normalisation

def nop(url, tables, ocr_data):
    return {
        "source_url": url,
        "extracted_at": datetime.now().isoformat(),
        "data": {
            "tables": tables,
            "image_text": ocr_data
        }
    }


# main code

def main():
    if len(sys.argv) != 2:
        print("Usage: python encrypt.py <URL>")
        sys.exit(1)

    url = sys.argv[1]

    print("Loading page (JavaScript supported)...")
    html, image_urls = lode(url)

    print("Extracting HTML tables...")
    tables = table(html)

    print("Running OCR on images...")
    ocr_data = etfi(image_urls, url)

    final_json = nop(url, tables, ocr_data)

    with open("output.json", "w", encoding="utf-8") as f:
        json.dump(final_json, f, indent=4, ensure_ascii=False)

    print("Extraction complete. Output saved to output.json")


if __name__ == "__main__":
    main()