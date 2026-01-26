"""
Page Crawler Module - Link Discovery & Pagination
Handles extracting post links from board/list pages and pagination.
"""

import sys
import os
import re
from urllib.parse import urljoin, urlparse, parse_qs
import requests
from bs4 import BeautifulSoup

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import BASE_URL, HEADERS, TIMEOUT


class PageType:
    """Enum for page types."""
    BOARD = "board"      # Gallery view (e.g., /stars, /ggor)
    LIST = "list"        # List view (e.g., /mgall, /issue)
    SEARCH = "search"    # Search results
    UNKNOWN = "unknown"


class PageCrawler:
    """Crawler for discovering post links from board/list pages."""
    
    def __init__(self):
        """Initialize the crawler with a requests session."""
        self.session = requests.Session()
        self.session.headers.update(HEADERS)
    
    def fetch_page(self, url):
        """
        Fetch a page and return the HTML content.
        
        Args:
            url (str): The URL to fetch
            
        Returns:
            str: HTML content, or None if failed
        """
        try:
            # Ensure full URL
            if not url.startswith('http'):
                url = urljoin(BASE_URL, url)
            
            print(f"\nFetching: {url}")
            response = self.session.get(url, timeout=TIMEOUT)
            response.raise_for_status()
            response.encoding = 'utf-8'
            
            print(f"✓ Success! Status: {response.status_code}")
            print(f"✓ Content length: {len(response.text)} characters")
            
            return response.text
        
        except requests.exceptions.RequestException as e:
            print(f"✗ Error fetching page: {e}")
            return None
    
    def detect_page_type(self, html):
        """
        Detect the type of page (board, list, or search).
        
        Args:
            html (str): HTML content
            
        Returns:
            str: PageType constant
        """
        soup = BeautifulSoup(html, 'lxml')
        
        # Check for search parameters in form
        form = soup.find('form', class_='bd_pg')
        if form:
            search_keyword_input = form.find('input', {'name': 'search_keyword'})
            if search_keyword_input and search_keyword_input.get('value'):
                return PageType.SEARCH
        
        # Check for board (gallery) view - look for ol with bd_lst class
        board_container = soup.find('ol', class_='bd_lst')
        if board_container:
            return PageType.BOARD
        
        # Check for list view - look for ul with bd_lst class
        list_container = soup.find('ul', class_='bd_lst')
        if list_container:
            return PageType.LIST
        
        return PageType.UNKNOWN
    
    def extract_post_links_board(self, soup, base_url):
        """
        Extract post links from board (gallery) pages.
        
        Args:
            soup (BeautifulSoup): Parsed HTML
            base_url (str): Base URL for constructing absolute URLs
            
        Returns:
            list: List of dictionaries with post_url and thumbnail_url
        """
        posts = []
        
        # Find the board container - just need ol with bd_lst class
        board_container = soup.find('ol', class_='bd_lst')
        if not board_container:
            print("⚠ Warning: Could not find board container")
            return posts
        
        # Find all post items
        post_items = board_container.find_all('li')
        print(f"✓ Found {len(post_items)} posts in board view")
        
        for item in post_items:
            # Extract post URL
            link = item.find('a', class_='hx')
            if not link or not link.get('href'):
                continue
            
            post_url = urljoin(base_url, link['href'])
            
            # Extract thumbnail
            thumbnail_img = item.find('img', class_='tmb')
            thumbnail_url = None
            if thumbnail_img and thumbnail_img.get('src'):
                thumbnail_url = urljoin(base_url, thumbnail_img['src'])
            
            posts.append({
                'post_url': post_url,
                'thumbnail_url': thumbnail_url
            })
        
        return posts
    
    def extract_post_links_list(self, soup, base_url):
        """
        Extract post links from list pages.
        
        Args:
            soup (BeautifulSoup): Parsed HTML
            base_url (str): Base URL for constructing absolute URLs
            
        Returns:
            list: List of dictionaries with post_url and thumbnail_url
        """
        posts = []
        
        # Find the list container - just need ul with bd_lst class
        list_container = soup.find('ul', class_='bd_lst')
        if not list_container:
            print("⚠ Warning: Could not find list container")
            return posts
        
        # Find all post items
        post_items = list_container.find_all('li', class_='clear')
        print(f"✓ Found {len(post_items)} posts in list view")
        
        for item in post_items:
            # Extract post URL
            link = item.find('a', class_='hx')
            if not link or not link.get('href'):
                continue
            
            post_url = urljoin(base_url, link['href'])
            
            # Extract thumbnail
            thumbnail_img = item.find('img', class_='tmb')
            thumbnail_url = None
            if thumbnail_img and thumbnail_img.get('src'):
                thumbnail_url = urljoin(base_url, thumbnail_img['src'])
            
            posts.append({
                'post_url': post_url,
                'thumbnail_url': thumbnail_url
            })
        
        return posts
    
    def get_post_links(self, page_url):
        """
        Get all post links from a board/list page.
        
        Args:
            page_url (str): URL of the board/list page
            
        Returns:
            dict: {
                'page_type': str,
                'posts': list of dicts with post_url and thumbnail_url,
                'pagination': dict with pagination info
            }
        """
        html = self.fetch_page(page_url)
        if not html:
            return None
        
        soup = BeautifulSoup(html, 'lxml')
        
        # Detect page type
        page_type = self.detect_page_type(html)
        print(f"✓ Page type detected: {page_type}")
        
        # Extract posts based on page type
        posts = []
        if page_type == PageType.BOARD:
            posts = self.extract_post_links_board(soup, page_url)
        elif page_type == PageType.LIST or page_type == PageType.SEARCH:
            posts = self.extract_post_links_list(soup, page_url)
        else:
            print("✗ Unknown page type, cannot extract posts")
            return None
        
        # Extract pagination info
        pagination = self.extract_pagination_info(soup, page_url)
        
        return {
            'page_type': page_type,
            'posts': posts,
            'pagination': pagination
        }
    
    def extract_pagination_info(self, soup, current_url):
        """
        Extract pagination information from the page.
        
        Args:
            soup (BeautifulSoup): Parsed HTML
            current_url (str): Current page URL
            
        Returns:
            dict: {
                'current_page': int,
                'total_pages': int,
                'next_page_url': str or None,
                'page_urls': list of tuples (page_num, url)
            }
        """
        pagination_info = {
            'current_page': 1,
            'total_pages': 1,
            'next_page_url': None,
            'page_urls': []
        }
        
        # Find pagination form
        pagination_form = soup.find('form', class_='bd_pg')
        if not pagination_form:
            print("⚠ No pagination found")
            return pagination_info
        
        fieldset = pagination_form.find('fieldset')
        if not fieldset:
            return pagination_info
        
        # Find current page
        current_page_elem = fieldset.find(['a', 'strong'], class_=['this', 'frst_last'])
        if current_page_elem:
            try:
                pagination_info['current_page'] = int(current_page_elem.get_text(strip=True))
            except ValueError:
                pass
        
        # Find all page links
        page_links = fieldset.find_all('a', href=True)
        page_numbers = []
        
        for link in page_links:
            # Skip direction arrows
            if 'direction' in link.get('class', []):
                # Check if it's next page arrow (right arrow)
                icon = link.find('i', class_='fa-angle-right')
                if icon:
                    next_url = link['href']
                    if not next_url.startswith('http'):
                        next_url = urljoin(BASE_URL, next_url)
                    pagination_info['next_page_url'] = next_url
                continue
            
            # Get page number from text
            page_text = link.get_text(strip=True)
            try:
                page_num = int(page_text)
                page_numbers.append(page_num)
                
                page_url = link['href']
                if not page_url.startswith('http'):
                    page_url = urljoin(BASE_URL, page_url)
                
                pagination_info['page_urls'].append((page_num, page_url))
            except ValueError:
                # Not a number, might be "first page" link
                if 'frst_last' in link.get('class', []):
                    page_url = link['href']
                    if not page_url.startswith('http'):
                        page_url = urljoin(BASE_URL, page_url)
                    pagination_info['page_urls'].append((1, page_url))
        
        # Estimate total pages from visible page numbers
        if page_numbers:
            pagination_info['total_pages'] = max(page_numbers)
        
        print(f"✓ Pagination: Page {pagination_info['current_page']} of ~{pagination_info['total_pages']}")
        if pagination_info['next_page_url']:
            print(f"✓ Next page available: {pagination_info['next_page_url']}")
        
        return pagination_info
    
    def upgrade_thumbnail_resolution(self, thumbnail_url):
        """
        Try to get a higher resolution version of the thumbnail.
        
        Args:
            thumbnail_url (str): Original thumbnail URL
            
        Returns:
            str: Higher resolution URL if available, otherwise original URL
        """
        if not thumbnail_url:
            return thumbnail_url
        
        # Pattern: /files/thumbnails/.../100x100.fill.jpg -> 300x300.fill.jpg
        upgraded_url = re.sub(r'100x100\.fill\.', '300x300.fill.', thumbnail_url)
        
        # If no change, return original
        if upgraded_url == thumbnail_url:
            return thumbnail_url
        
        # Check if upgraded version exists (HEAD request)
        try:
            response = self.session.head(upgraded_url, timeout=5)
            if response.status_code == 200:
                print(f"  ✓ Upgraded thumbnail: 100x100 → 300x300")
                return upgraded_url
            else:
                return thumbnail_url
        except:
            return thumbnail_url
    
    def crawl_with_pagination(self, start_url, page_mode='prompt', start_page=1, end_page=None):
        """
        Crawl multiple pages with pagination control.
        
        Args:
            start_url (str): Starting URL
            page_mode (str): 'prompt', 'single', 'first', 'all', 'range'
            start_page (int): Starting page number for range mode
            end_page (int): Ending page number for range mode
            
        Returns:
            list: All collected posts from all pages
        """
        all_posts = []
        current_url = start_url
        page_count = 0
        
        while current_url:
            page_count += 1
            
            # Get posts from current page
            result = self.get_post_links(current_url)
            if not result:
                break
            
            posts = result['posts']
            pagination = result['pagination']
            
            # Upgrade thumbnails
            print("\n" + "=" * 60)
            print("UPGRADING THUMBNAILS")
            print("=" * 60)
            for post in posts:
                if post['thumbnail_url']:
                    post['thumbnail_url'] = self.upgrade_thumbnail_resolution(post['thumbnail_url'])
            
            all_posts.extend(posts)
            
            print(f"\n✓ Collected {len(posts)} posts from page {pagination['current_page']}")
            print(f"✓ Total posts so far: {len(all_posts)}")
            
            # Determine if we should continue
            should_continue = False
            next_url = pagination['next_page_url']
            
            if page_mode == 'single' or page_mode == 'first':
                break
            elif page_mode == 'all':
                should_continue = next_url is not None
            elif page_mode == 'range':
                if end_page and pagination['current_page'] >= end_page:
                    break
                should_continue = next_url is not None
            elif page_mode == 'prompt':
                if next_url:
                    print(f"\n{'=' * 60}")
                    print(f"Next page available: Page {pagination['current_page'] + 1}")
                    response = input("Continue to next page? (y/n/all): ").strip().lower()
                    if response == 'y':
                        should_continue = True
                    elif response == 'all':
                        page_mode = 'all'  # Switch to all mode
                        should_continue = True
                    else:
                        break
            
            # Move to next page
            if should_continue and next_url:
                current_url = next_url
            else:
                break
        
        print(f"\n{'=' * 60}")
        print(f"✓ Crawling complete! Collected {len(all_posts)} posts from {page_count} page(s)")
        print(f"{'=' * 60}")
        
        return all_posts


# Test function
def test_crawler():
    """Test the crawler with different page types."""
    print("=" * 70)
    print("PAGE CRAWLER TEST")
    print("=" * 70)
    
    crawler = PageCrawler()
    
    # Test URLs
    test_cases = [
        {
            'name': 'Board Page (Gallery)',
            'url': 'https://www.kgirls.net/ggor',
            'expected_type': PageType.BOARD
        },
        {
            'name': 'List Page',
            'url': 'https://www.kgirls.net/mgall',
            'expected_type': PageType.LIST
        }
    ]
    
    for test in test_cases:
        print(f"\n{'=' * 70}")
        print(f"Testing: {test['name']}")
        print(f"URL: {test['url']}")
        print(f"{'=' * 70}")
        
        result = crawler.get_post_links(test['url'])
        
        if result:
            print(f"\n✓ Page Type: {result['page_type']}")
            print(f"✓ Posts Found: {len(result['posts'])}")
            
            if result['posts']:
                print(f"\nFirst 3 posts:")
                for i, post in enumerate(result['posts'][:3], 1):
                    print(f"  {i}. {post['post_url']}")
                    if post['thumbnail_url']:
                        print(f"     Thumbnail: {post['thumbnail_url']}")
            
            print(f"\nPagination Info:")
            print(f"  Current Page: {result['pagination']['current_page']}")
            print(f"  Total Pages: ~{result['pagination']['total_pages']}")
            print(f"  Has Next: {'Yes' if result['pagination']['next_page_url'] else 'No'}")
        else:
            print("✗ Test failed")
    
    print(f"\n{'=' * 70}")
    print("✓ CRAWLER TEST COMPLETE!")
    print(f"{'=' * 70}")


if __name__ == "__main__":
    test_crawler()
