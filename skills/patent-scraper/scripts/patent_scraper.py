import os
import sys
import time
import requests
import random
import argparse
from playwright.sync_api import sync_playwright, Error as PlaywrightError
from urllib.parse import urljoin, urlparse, parse_qs

def ensure_dir(directory):
    if not os.path.exists(directory):
        os.makedirs(directory)
        print(f"Created directory: {directory}")

def download_file(url, folder, referer):
    # ... (rest of function unchanged, just ensuring it's here for context in multi_replace if needed)
    # Actually, I'll keep it as is.
    local_filename = url.split('/')[-1]
    local_filename = local_filename.split('?')[0]
    if not local_filename.endswith('.pdf'):
        local_filename += '.pdf'
    
    path = os.path.join(folder, local_filename)
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Referer': referer
    }
    
    try:
        with requests.get(url, stream=True, timeout=30, headers=headers) as r:
            r.raise_for_status()
            with open(path, 'wb') as f:
                for chunk in r.iter_content(chunk_size=8192):
                    f.write(chunk)
        print(f"   [OK] Downloaded: {local_filename}")
        return True
    except Exception as e:
        print(f"   [ERROR] Failed to download {url}: {e}")
        return False

def safe_goto(page, url, retries=3, base_delay=5):
    """Navigates to a URL with retries and exponential backoff."""
    for i in range(retries):
        try:
            # Add random jitter to delayed retries
            if i > 0:
                delay = base_delay * (2 ** (i - 1)) + random.uniform(1, 5)
                print(f"   Retrying in {delay:.2f}s... (Attempt {i+1}/{retries})")
                time.sleep(delay)
            
            page.goto(url, wait_until="domcontentloaded", timeout=45000)
            return True
        except PlaywrightError as e:
            print(f"   [WARNING] Navigation failed: {e}")
            if "ERR_CONNECTION_RESET" in str(e) or "ERR_NETWORK_CHANGED" in str(e):
                continue
            if i == retries - 1:
                raise e
    return False

def main():
    parser = argparse.ArgumentParser(description="FreePatentsOnline Scraper")
    parser.add_argument("--topic", type=str, required=True, help="Search topic")
    parser.add_argument("--start", type=int, default=1, help="Starting index (1-based, default: 1)")
    parser.add_argument("--end", type=int, default=10, help="Ending index (inclusive, default: 10)")
    parser.add_argument("--output", type=str, default="patent_pdfs", help="Output directory folder")
    
    args = parser.parse_args()
    
    if args.start < 1:
        print("Error: --start must be >= 1")
        sys.exit(1)
    if args.end < args.start:
        print("Error: --end must be >= --start")
        sys.exit(1)

    ensure_dir(args.output)
    
    print(f"Searching for: '{args.topic}'")
    print(f"Target range: {args.start} to {args.end}")
    
    results_per_page = 50
    start_page = (args.start - 1) // results_per_page + 1
    end_page = (args.end - 1) // results_per_page + 1
    
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context()
        page = context.new_page()
        
        patent_details = [] # List of (patent_id, detail_url)
        
        # 1. Collect detail page URLs
        for p_idx in range(start_page, end_page + 1):
            search_url = f"https://www.freepatentsonline.com/result.html?p={p_idx}&query_txt={args.topic.replace(' ', '+')}&search=Search"
            print(f"Searching Page {p_idx}...")
            
            if not safe_goto(page, search_url):
                print(f"Failed to load search results for page {p_idx}")
                break
            
            # Wait for results table
            try:
                page.wait_for_selector('table.listing_table', timeout=15000)
            except:
                print(f"No results found on page {p_idx} or page failed to load.")
                break
            
            # Extract links
            rows = page.locator('table.listing_table tr').all()
            # First row is header
            for row in rows[1:]:
                cells = row.locator('td').all()
                if len(cells) < 3:
                    continue
                
                # Check current index
                try:
                    # Column 1 (Match) contains the number in a label
                    current_idx_text = cells[0].inner_text().strip()
                    current_idx = int(current_idx_text.replace('.', ''))
                except:
                    continue
                
                if current_idx > args.end:
                    break
                if current_idx >= args.start:
                    # Column 2 is Patent ID, Column 3 is Title and Link
                    link_element = cells[2].locator('a').first
                    href = link_element.get_attribute('href')
                    if href:
                        full_url = urljoin("https://www.freepatentsonline.com/", href)
                        patent_id = cells[1].inner_text().strip()
                        patent_details.append((patent_id, full_url))
            
            if len(patent_details) >= (args.end - args.start + 1):
                break
                
            # Random delay between search pages
            time.sleep(random.uniform(2, 5))
        
        print(f"Found {len(patent_details)} patents in range. Starting downloads...")
        
        # 2. Visit each detail page and download PDF
        downloaded_count = 0
        for patent_id, detail_url in patent_details:
            print(f"Processing Patent {patent_id}...")
            
            if not safe_goto(page, detail_url):
                print(f"   [ERROR] Could not load detail page for {patent_id}")
                continue
            
            try:
                # 1. Find the link to the PDF viewer page
                # Based on research, text contains "Download PDF"
                pdf_viewer_link_locator = page.locator('a:has-text("Download PDF")')
                if pdf_viewer_link_locator.count() == 0:
                    # Fallback to general .pdf link
                    pdf_viewer_link_locator = page.locator('a[href$=".pdf"]')
                
                if pdf_viewer_link_locator.count() > 0:
                    viewer_url = pdf_viewer_link_locator.first.get_attribute('href')
                    if viewer_url:
                        full_viewer_url = urljoin("https://www.freepatentsonline.com/", viewer_url)
                        
                        # 2. Navigate to the viewer page (which is HTML, not PDF)
                        print(f"   Navigating to viewer: {full_viewer_url}")
                        if not safe_goto(page, full_viewer_url):
                            print(f"   [ERROR] Could not load viewer page for {patent_id}")
                            continue
                        
                        # 3. Find the real PDF source in the iframe
                        # The PDF is typically in an iframe with src from s3.amazonaws.com
                        try:
                            # Wait for iframe to appear
                            page.wait_for_selector('iframe[src*="s3.amazonaws.com"]', timeout=15000)
                            iframe_locator = page.locator('iframe[src*="s3.amazonaws.com"]')
                            real_pdf_url = iframe_locator.first.get_attribute('src')
                            
                            if real_pdf_url:
                                # Remove the #view=FitH fragment if present
                                real_pdf_url = real_pdf_url.split('#')[0]
                                
                                print(f"   Downloading real PDF from S3...")
                                if download_file(real_pdf_url, args.output, full_viewer_url):
                                    downloaded_count += 1
                                # Random delay between downloads
                                time.sleep(random.uniform(2, 6))
                            else:
                                print(f"   [SKIP] Could not find real PDF source in iframe for {patent_id}")
                        except:
                            print(f"   [SKIP] Iframe with real PDF not found on viewer page for {patent_id}")
                    else:
                        print(f"   [SKIP] Could not find viewer href for {patent_id}")
                else:
                    print(f"   [SKIP] PDF viewer link not found for {patent_id}")
            except Exception as e:
                print(f"   [ERROR] Error processing {patent_id}: {e}")
        
        print(f"\nTask Complete. Downloaded {downloaded_count} PDFs to '{args.output}'.")
        browser.close()

if __name__ == "__main__":
    main()
