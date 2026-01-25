"""
Post Scraper Module - Phase 1: Extraction Logic
Handles fetching and parsing individual post pages.
"""

import requests
from bs4 import BeautifulSoup
import sys
import os
from urllib.parse import urlparse

# Add parent directory to path to import config
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import HEADERS, TIMEOUT
from utils.text_utils import translate_post_data, sanitize_filename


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
            
            # Force UTF-8 encoding for Korean content
            response.encoding = 'utf-8'
            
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
        
        # Initialize data structure
        data = {
            "url": url,
            "original_title": "",
            "translated_title": "",  # Will be filled by translation utility later
            "category": "",
            "translated_category": "",  # Will be filled by translation utility later
            "post_date": "",
            "likes": 0,
            "media_urls": [],
            "post_description": "",
            "translated_description": "",  # Will be filled by translation utility later
        }
        
        print("\n" + "=" * 60)
        print("PARSING POST DATA")
        print("=" * 60)
        
        # Extract metadata from .top_area.ngeb
        top_area = soup.find('div', class_='top_area ngeb')
        if top_area:
            # Extract title
            title_tag = top_area.find('h1', class_='np_18px')
            if title_tag:
                title_link = title_tag.find('a')
                if title_link:
                    data['original_title'] = title_link.get_text(strip=True)
                    print(f"✓ Title: {data['original_title']}")
            
            # Extract category (optional)
            category_tag = top_area.find('strong', class_='cate fl')
            if category_tag:
                data['category'] = category_tag.get_text(strip=True)
                print(f"✓ Category: {data['category']}")
            else:
                print("⚠ Category: Not found (optional field)")
            
            # Extract date
            date_tag = top_area.find('span', class_='date m_no')
            if date_tag:
                data['post_date'] = date_tag.get_text(strip=True)
                print(f"✓ Date: {data['post_date']}")
        else:
            print("✗ Warning: Could not find .top_area.ngeb container")
        
        # Extract media URLs from .main_content
        main_content = soup.find('div', class_='main_content')
        if main_content:
            # Extract videos
            videos = main_content.find_all('video')
            for video in videos:
                src = video.get('src')
                if src:
                    # Handle relative URLs
                    if src.startswith('/'):
                        src = 'https://www.kgirls.net' + src
                    data['media_urls'].append(src)
            
            # Extract images
            images = main_content.find_all('img')
            for img in images:
                src = img.get('src')
                if src:
                    # Handle relative URLs
                    if src.startswith('/'):
                        src = 'https://www.kgirls.net' + src
                    data['media_urls'].append(src)
            
            print(f"✓ Media files found: {len(data['media_urls'])}")
            print(f"  - Videos: {len(videos)}")
            print(f"  - Images: {len(images)}")
            
            # Extract post description from paragraphs
            paragraphs = main_content.find_all('p')
            description_parts = []
            
            for p in paragraphs:
                # Skip paragraphs that contain media
                if p.find('video') or p.find('img'):
                    continue
                
                # Get text and clean it
                text = p.get_text(strip=True)
                
                # Skip empty paragraphs or those with just &nbsp;
                if text and text != '':
                    description_parts.append(text)
            
            if description_parts:
                data['post_description'] = ' '.join(description_parts)
                print(f"✓ Description: {data['post_description'][:50]}..." if len(data['post_description']) > 50 else f"✓ Description: {data['post_description']}")
            else:
                print("⚠ Description: Not found (optional field)")
        else:
            print("✗ Warning: Could not find .main_content container")
        
        # Extract like count
        like_count_tag = soup.find('span', id='vm_v_count')
        if like_count_tag:
            try:
                data['likes'] = int(like_count_tag.get_text(strip=True))
                print(f"✓ Likes: {data['likes']}")
            except ValueError:
                print("✗ Warning: Could not parse like count")
        else:
            print("⚠ Likes: Not found")
        
        print("=" * 60)
        
        # Translate Korean text to English
        data = translate_post_data(data)
        
        return data
    
    def scrape_post(self, url):
        """
        Complete workflow: fetch page and parse post data.
        
        Args:
            url (str): The URL of the post to scrape
            
        Returns:
            dict: Complete post data with all fields, or None if failed
        """
        html = self.fetch_page(url)
        if not html:
            print(f"✗ Failed to fetch page: {url}")
            return None
        
        return self.parse_post(url)



def visualize_download_structure(post_data):
    """
    Visualize how the post would be organized in the file system.
    
    Args:
        post_data (dict): The post data with media URLs
    """
    if not post_data:
        print("⚠ No post data to visualize")
        return
    
    print("\n" + "=" * 60)
    print("FILE SYSTEM STRUCTURE PREVIEW")
    print("=" * 60)
    
    # Create folder name from translated title (fallback to original if no translation)
    title = post_data.get('translated_title') or post_data.get('original_title') or 'untitled'
    folder_name = sanitize_filename(title)
    
    print(f"\n📁 data/")
    print(f"│")
    print(f"├── 📄 database.json")
    print(f"│")
    print(f"└── 📁 {folder_name}/")
    
    # Group media by type
    videos = []
    images = []
    
    for url in post_data.get('media_urls', []):
        ext = os.path.splitext(urlparse(url).path)[1].lower()
        if ext in ['.mp4', '.webm', '.mov']:
            videos.append(url)
        elif ext in ['.jpg', '.jpeg', '.png', '.gif', '.webp']:
            images.append(url)
        else:
            # Try to guess from URL
            if 'mp4' in url.lower():
                videos.append(url)
            else:
                images.append(url)
    
    media_count = len(videos) + len(images)
    
    # Show video files
    for i, url in enumerate(videos, 1):
        ext = os.path.splitext(urlparse(url).path)[1] or '.mp4'
        filename = f"video_{i:02d}{ext}"
        is_last_video = (i == len(videos) and len(images) == 0)
        prefix = "    └──" if is_last_video else "    ├──"
        print(f"{prefix} 🎬 {filename}")
    
    # Show image files
    for i, url in enumerate(images, 1):
        ext = os.path.splitext(urlparse(url).path)[1] or '.jpg'
        filename = f"image_{i:02d}{ext}"
        is_last = (i == len(images))
        prefix = "    └──" if is_last else "    ├──"
        print(f"{prefix} 🖼️  {filename}")
    
    print("\n" + "-" * 60)
    print(f"Total files in folder: {media_count}")
    print(f"  - Videos: {len(videos)}")
    print(f"  - Images: {len(images)}")
    print(f"Folder size on disk: ~{media_count * 15} MB (estimated)")
    print("=" * 60)


# Test function
def test_scraper():
    """Test the scraper with a known URL."""
    print("=" * 60)
    print("POST SCRAPER TEST")
    print("=" * 60)
    
    scraper = PostScraper()
    test_url = "https://www.kgirls.net/ggor/533949"
    
    print(f"\nTesting with URL: {test_url}\n")
    
    # Save HTML for debugging
    html = scraper.fetch_page(test_url)
    if html:
        debug_file = "debug_html.html"
        with open(debug_file, 'w', encoding='utf-8') as f:
            f.write(html)
        print(f"\n✓ HTML saved to {debug_file} for inspection")
    
    result = scraper.parse_post(test_url)
    
    print("\n" + "=" * 60)
    print("EXTRACTION RESULTS")
    print("=" * 60)
    
    if result:
        print(f"URL: {result['url']}")
        print(f"Title (KR): {result['original_title']}")
        print(f"Title (EN): {result['translated_title']}")
        print(f"Category (KR): {result['category'] or 'N/A'}")
        print(f"Category (EN): {result['translated_category'] or 'N/A'}")
        print(f"Date: {result['post_date']}")
        print(f"Likes: {result['likes']}")
        print(f"Media files: {len(result['media_urls'])}")
        print(f"Description (KR): {result['post_description'][:80]}..." if len(result['post_description']) > 80 else f"Description (KR): {result['post_description']}")
        print(f"Description (EN): {result['translated_description'][:80]}..." if len(result['translated_description']) > 80 else f"Description (EN): {result['translated_description']}")
        
        # Visualize folder structure
        visualize_download_structure(result)
        
        print("\n✓ Test successful!")
        print("\nNext steps:")
        print("1. Create database_manager.py for JSON persistence")
        print("2. Implement downloader.py for media downloads")
        print("3. Move to Phase 5: Downloader Implementation")
    else:
        print("✗ Test failed - Could not parse post data")
    
    print("=" * 60)
    
    return result


if __name__ == "__main__":
    test_scraper()
