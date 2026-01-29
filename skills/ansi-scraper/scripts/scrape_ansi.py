import os
import time
import requests
import argparse
import math
from playwright.sync_api import sync_playwright

def ensure_dir(directory):
    if not os.path.exists(directory):
        os.makedirs(directory)
        print(f"Created directory: {directory}")

def download_file(url, folder):
    local_filename = url.split('/')[-1]
    local_filename = local_filename.split('?')[0]
    path = os.path.join(folder, local_filename)
    
    try:
        with requests.get(url, stream=True, timeout=30) as r:
            r.raise_for_status()
            with open(path, 'wb') as f:
                for chunk in r.iter_content(chunk_size=8192):
                    f.write(chunk)
        print(f"Downloaded: {local_filename}")
        return True
    except Exception as e:
        print(f"Failed to download {url}: {e}")
        return False

def main():
    parser = argparse.ArgumentParser(description="ANSI Standards Action Archive Scraper")
    parser.add_argument("--start", type=int, default=1, help="Starting index (1-based, default: 1)")
    parser.add_argument("--end", type=int, default=100, help="Ending index (default: 100)")
    parser.add_argument("--output", type=str, default="pdf_downloads", help="Output directory name")
    
    args = parser.parse_args()
    
    base_url = "https://www.ansi.org/resource-center/standards-action/standards-action-archive"
    ensure_dir(args.output)
    
    print(f"Goal: Download items {args.start} to {args.end} into '{args.output}'")
    
    # We use 100 results per page for efficiency
    page_size = 100
    
    # Calculate which "pages" we need to visit
    # The site uses 0-indexed 'first' parameter
    # e.g. start=201, end=300 -> we need first=200
    first_page_idx = (args.start - 1) // page_size
    last_page_idx = (args.end - 1) // page_size
    
    print("Launching browser...")
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        
        all_pdf_urls = {} # map index -> url
        
        for p_idx in range(first_page_idx, last_page_idx + 1):
            first_val = p_idx * page_size
            target_url = f"{base_url}#first={first_val}&sort=%40standardsactioncreateddate%20descending&numberOfResults={page_size}"
            
            print(f"Navigating to page {p_idx + 1} (Offset {first_val})...")
            # Navigate and wait for content
            page.goto(target_url)
            
            try:
                # Wait for the presence of download links
                page.wait_for_selector('a.score-button.clickable-area[href$=".pdf"]', timeout=30000)
                # Small buffer for Coveo to stabilize
                time.sleep(5)
                
                # Extract links
                links = page.locator('a.score-button.clickable-area[href$=".pdf"]').all()
                print(f"Found {len(links)} PDF links on this page.")
                
                for i, link in enumerate(links):
                    overall_idx = first_val + i + 1
                    # Check if this index is within our requested range
                    if args.start <= overall_idx <= args.end:
                        url = link.get_attribute('href')
                        if url:
                            if not url.startswith('http'):
                                url = 'https://www.ansi.org' + url
                            all_pdf_urls[overall_idx] = url
                            
            except Exception as e:
                print(f"Warning: Could not load results for page offset {first_val}: {e}")

        # Download collected URLs
        sorted_indices = sorted(all_pdf_urls.keys())
        if not sorted_indices:
            print("No PDF links found in the specified range.")
        else:
            print(f"Total files to download: {len(sorted_indices)}")
            count = 0
            for idx in sorted_indices:
                url = all_pdf_urls[idx]
                print(f"[{idx}/{args.end}] ", end="")
                success = download_file(url, args.output)
                if success:
                    count += 1
            print(f"\nFinished. Successfully downloaded {count} files to '{args.output}'.")
        
        browser.close()

if __name__ == "__main__":
    main()
