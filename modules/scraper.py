"""
Post Scraper Module - Phase 1: Extraction Logic
Handles fetching and parsing individual post pages.
"""

import requests
from bs4 import BeautifulSoup
import sys
import os

# Add parent directory to path to import config
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import HEADERS, TIMEOUT


class PostScraper:
    """Scraper for individual post pages."""
    
    def __init__(self):
        """Initialize the scraper."""
        self.session = requests.Session()
        self.session.headers.update(HEADERS)
    
    def fetch_page(self, url):
        """
        Fetch HTML content from a URL.
        
        Args:
            url (str): The URL to fetch
            
        Returns:
            str: HTML content if successful, None otherwise
        """
        try:
            print(f"Fetching: {url}")
            response = self.session.get(url, timeout=TIMEOUT)
            response.raise_for_status()  # Raise exception for bad status codes
            
            print(f"✓ Success! Status: {response.status_code}")
            print(f"✓ Content length: {len(response.text)} characters")
            print(f"✓ Content type: {response.headers.get('Content-Type', 'Unknown')}")
            
            return response.text
            
        except requests.exceptions.Timeout:
            print(f"✗ Error: Request timed out after {TIMEOUT} seconds")
            return None
        except requests.exceptions.HTTPError as e:
            print(f"✗ HTTP Error: {e}")
            return None
        except requests.exceptions.ConnectionError:
            print(f"✗ Connection Error: Failed to connect to {url}")
            return None
        except Exception as e:
            print(f"✗ Unexpected error: {type(e).__name__}: {e}")
            return None
    
    def parse_post(self, url):
        """
        Parse a post page and extract data.
        
        Args:
            url (str): The post URL to parse
            
        Returns:
            dict: Extracted post data, or None if failed
        """
        html = self.fetch_page(url)
        if not html:
            return None
        
        # Create BeautifulSoup object
        soup = BeautifulSoup(html, 'html.parser')
        
        # Placeholder structure - we'll fill this in once we inspect the HTML
        data = {
            "url": url,
            "original_title": "",
            "translated_title": "",
            "post_date": "",
            "likes": 0,
            "dislikes": 0,
            "media_urls": [],
        }
        
        # TODO: Implement actual parsing logic after inspecting HTML structure
        print("\n⚠ Parsing logic not yet implemented")
        print("⚠ Next step: Inspect the HTML to find CSS selectors")
        
        return data


# Test function
def test_scraper():
    """Test the scraper with a known URL."""
    print("=" * 60)
    print("POST SCRAPER TEST")
    print("=" * 60)
    
    scraper = PostScraper()
    test_url = "https://www.kgirls.net/ggor/533949"
    
    print(f"\nTesting with URL: {test_url}\n")
    
    result = scraper.parse_post(test_url)
    
    print("\n" + "=" * 60)
    if result:
        print("✓ Test successful - HTML fetched successfully!")
        print("\nNext steps:")
        print("1. Save the HTML to inspect it")
        print("2. Use browser DevTools (F12) to find CSS selectors")
        print("3. Implement parsing logic in parse_post()")
    else:
        print("✗ Test failed - Could not fetch HTML")
    print("=" * 60)
    
    return result


if __name__ == "__main__":
    test_scraper()
