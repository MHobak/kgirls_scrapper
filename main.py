#!/usr/bin/env python3
"""
Main Entry Point - kgirls Scraper
Orchestrates crawling, scraping, downloading, and database operations.
"""

import sys
import os
import argparse
from urllib.parse import urlparse

# Add project to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from modules.crawler import PageCrawler
from modules.scraper import PostScraper
from modules.downloader import MediaDownloader
from utils.database_manager import DatabaseManager
from utils.text_utils import sanitize_filename
from config import BASE_URL, DOWNLOAD_DIR


class KgirlsScraper:
    """Main scraper orchestrator."""
    
    def __init__(self, verbose=False, skip_existing=True, no_thumbnails=False, output_dir=None):
        """
        Initialize the scraper with configuration.
        
        Args:
            verbose (bool): Enable verbose output
            skip_existing (bool): Skip posts already in database
            no_thumbnails (bool): Skip thumbnail downloads
            output_dir (str): Custom output directory
        """
        self.verbose = verbose
        self.skip_existing = skip_existing
        self.no_thumbnails = no_thumbnails
        self.output_dir = output_dir or DOWNLOAD_DIR
        
        # Initialize components
        self.crawler = PageCrawler()
        self.scraper = PostScraper()
        self.downloader = MediaDownloader()
        self.db = DatabaseManager()
        
        self.log("✓ Scraper initialized")
    
    def log(self, message, force=False):
        """Print message if verbose mode is enabled."""
        if self.verbose or force:
            print(message)
    
    def is_post_url(self, url):
        """
        Check if URL is a single post URL.
        
        Args:
            url (str): URL to check
            
        Returns:
            bool: True if it's a post URL, False if it's a board/list page
        """
        # Post URLs have format: /board/post_id (e.g., /ggor/533949)
        # Board URLs are just: /board or /board?page=N
        parsed = urlparse(url)
        path_parts = [p for p in parsed.path.split('/') if p]
        
        # If path has 2 parts and second part is numeric, it's a post
        if len(path_parts) == 2:
            try:
                int(path_parts[1])
                return True
            except ValueError:
                pass
        
        return False
    
    def download_single_post(self, url):
        """
        Download a single post.
        
        Args:
            url (str): Post URL
            
        Returns:
            bool: True if successful, False otherwise
        """
        print("\n" + "=" * 70)
        print("DOWNLOADING SINGLE POST")
        print("=" * 70)
        print(f"URL: {url}\n")
        
        # Check if already exists
        if self.skip_existing and self.db.post_exists(url):
            existing = self.db.get_post(url)
            print(f"⚠ Post already exists in database!")
            print(f"   Title: {existing.get('translated_title')}")
            print(f"   Date: {existing.get('post_date')}")
            print(f"   Media files: {len(existing.get('media', []))}")
            print("\n⚠ Skipping (already downloaded)")
            return True
        
        # Scrape post data
        self.log("Scraping post data...")
        post_data = self.scraper.scrape_post(url)
        
        if not post_data:
            print("✗ Failed to scrape post")
            return False
        
        print(f"\n✓ Post scraped: {post_data['translated_title']}")
        print(f"  Category: {post_data['translated_category'] or 'N/A'}")
        print(f"  Date: {post_data['post_date']}")
        print(f"  Likes: {post_data['likes']}")
        print(f"  Media files: {len(post_data['media_urls'])}")
        
        # Prepare download folder
        safe_title = sanitize_filename(post_data['translated_title'])
        download_folder = os.path.join(self.output_dir, safe_title)
        os.makedirs(download_folder, exist_ok=True)
        
        self.log(f"\n✓ Download folder: {download_folder}")
        
        # Download media files
        print(f"\nDownloading {len(post_data['media_urls'])} media files...")
        results = self.downloader.download_media_list(
            media_urls=post_data['media_urls'],
            destination_path=download_folder
        )
        
        print(f"\n✓ Download complete:")
        print(f"   Successful: {len(results['success'])}")
        print(f"   Failed: {len(results['failed'])}")
        print(f"   Skipped: {len(results['skipped'])}")
        
        # Save to database
        success = self.db.add_post(post_data, results, local_directory=download_folder)
        
        if success:
            print("✓ Post saved to database")
        else:
            print("✗ Failed to save post to database")
        
        print("=" * 70)
        return success
    
    def download_from_page(self, url, page_mode='prompt', start_page=1, end_page=None):
        """
        Download posts from a board/list page with pagination.
        
        Args:
            url (str): Board/list page URL
            page_mode (str): Pagination mode (prompt/single/all/range)
            start_page (int): Starting page for range mode
            end_page (int): Ending page for range mode
            
        Returns:
            dict: Statistics about downloaded posts
        """
        print("\n" + "=" * 70)
        print("CRAWLING PAGE FOR POSTS")
        print("=" * 70)
        print(f"URL: {url}")
        print(f"Mode: {page_mode}\n")
        
        stats = {
            'total_posts_found': 0,
            'posts_downloaded': 0,
            'posts_skipped': 0,
            'posts_failed': 0
        }
        
        # Crawl with pagination
        all_posts = self.crawler.crawl_with_pagination(
            start_url=url,
            page_mode=page_mode,
            start_page=start_page,
            end_page=end_page
        )
        
        stats['total_posts_found'] = len(all_posts)
        
        if not all_posts:
            print("✗ No posts found")
            return stats
        
        print(f"\n{'=' * 70}")
        print(f"PROCESSING {len(all_posts)} POSTS")
        print(f"{'=' * 70}\n")
        
        # Download each post
        for i, post_info in enumerate(all_posts, 1):
            post_url = post_info['post_url']
            thumbnail_url = post_info.get('thumbnail_url')
            
            print(f"\n[{i}/{len(all_posts)}] Processing: {post_url}")
            
            # Check if already exists
            if self.skip_existing and self.db.post_exists(post_url):
                # Post exists, but check if thumbnail needs to be downloaded
                if thumbnail_url and not self.no_thumbnails:
                    post_record = self.db.get_post(post_url)
                    if post_record:
                        current_thumbnails = post_record.get('thumbnails', [])
                        
                        # Download thumbnail if field is empty
                        if not current_thumbnails:
                            print(f"  ⚠ Already in database, but downloading missing thumbnail")
                            local_dir = post_record.get('local_directory')
                            
                            if local_dir:
                                try:
                                    thumbnail_path = os.path.join(local_dir, "thumbnail.jpg")
                                    
                                    # Check if file already exists
                                    if os.path.exists(thumbnail_path):
                                        print(f"  ✓ Thumbnail file exists, updating database")
                                        current_thumbnails.append(thumbnail_path)
                                        self.db.update_post(post_url, {'thumbnails': current_thumbnails})
                                    else:
                                        # Download the thumbnail
                                        self.log(f"  Downloading thumbnail: {thumbnail_url}")
                                        result = self.downloader.download_file(thumbnail_url, local_dir, "thumbnail.jpg")
                                        
                                        if result:
                                            current_thumbnails.append(thumbnail_path)
                                            self.db.update_post(post_url, {'thumbnails': current_thumbnails})
                                            print(f"  ✓ Thumbnail downloaded and added to database")
                                        else:
                                            print(f"  ⚠ Failed to download thumbnail")
                                except Exception as e:
                                    print(f"  ⚠ Error downloading thumbnail: {e}")
                        else:
                            print(f"  ⚠ Already in database with thumbnail, skipping")
                else:
                    print(f"  ⚠ Already in database, skipping")
                
                stats['posts_skipped'] += 1
                continue
            
            # Download the post
            try:
                success = self.download_single_post(post_url)
                
                if success:
                    stats['posts_downloaded'] += 1
                    
                    # Download thumbnail if available and not disabled
                    if thumbnail_url and not self.no_thumbnails:
                        self.log(f"  Downloading thumbnail: {thumbnail_url}")
                        
                        # Get the post's local directory
                        post_record = self.db.get_post(post_url)
                        if post_record:
                            local_dir = post_record.get('local_directory')
                            if local_dir:
                                try:
                                    thumbnail_path = os.path.join(local_dir, "thumbnail.jpg")
                                    result = self.downloader.download_file(thumbnail_url, local_dir, "thumbnail.jpg")
                                    
                                    if result:
                                        # Update database with thumbnail
                                        current_thumbnails = post_record.get('thumbnails', [])
                                        if thumbnail_path not in current_thumbnails:
                                            current_thumbnails.append(thumbnail_path)
                                            self.db.update_post(post_url, {'thumbnails': current_thumbnails})
                                        self.log(f"  ✓ Thumbnail downloaded")
                                except Exception as e:
                                    self.log(f"  ⚠ Failed to download thumbnail: {e}")
                else:
                    stats['posts_failed'] += 1
            
            except Exception as e:
                print(f"  ✗ Error processing post: {e}")
                stats['posts_failed'] += 1
                continue
        
        # Print summary
        print(f"\n{'=' * 70}")
        print("DOWNLOAD SUMMARY")
        print(f"{'=' * 70}")
        print(f"Total posts found: {stats['total_posts_found']}")
        print(f"Posts downloaded: {stats['posts_downloaded']}")
        print(f"Posts skipped: {stats['posts_skipped']}")
        print(f"Posts failed: {stats['posts_failed']}")
        print(f"{'=' * 70}\n")
        
        return stats
    
    def run(self, url, page_mode='prompt', start_page=1, end_page=None):
        """
        Main execution method.
        
        Args:
            url (str): Starting URL (post or board/list page)
            page_mode (str): Pagination mode
            start_page (int): Starting page for range mode
            end_page (int): Ending page for range mode
            
        Returns:
            bool: True if successful
        """
        # Determine if single post or board page
        if self.is_post_url(url):
            return self.download_single_post(url)
        else:
            stats = self.download_from_page(url, page_mode, start_page, end_page)
            return stats['posts_failed'] == 0


def interactive_menu():
    """Display interactive menu for user-friendly operation."""
    print("\n" + "=" * 70)
    print("KGIRLS SCRAPER - INTERACTIVE MENU")
    print("=" * 70)
    
    # Get URL
    url = input("\nEnter URL (post or board/list page): ").strip()
    if not url:
        print("✗ URL is required")
        return
    
    # Detect if post or board
    scraper_temp = KgirlsScraper(verbose=False)
    is_post = scraper_temp.is_post_url(url)
    
    if is_post:
        print("\n✓ Detected: Single post URL")
        page_mode = 'single'
        start_page = 1
        end_page = None
    else:
        print("\n✓ Detected: Board/List page URL")
        
        # Get pagination mode
        print("\nPagination mode:")
        print("  1. Single page only")
        print("  2. All pages")
        print("  3. Page range")
        print("  4. Prompt after each page")
        
        mode_choice = input("\nSelect mode (1-4) [default: 4]: ").strip() or "4"
        
        mode_map = {
            '1': 'single',
            '2': 'all',
            '3': 'range',
            '4': 'prompt'
        }
        
        page_mode = mode_map.get(mode_choice, 'prompt')
        start_page = 1
        end_page = None
        
        if page_mode == 'range':
            start_input = input("Starting page [default: 1]: ").strip()
            end_input = input("Ending page: ").strip()
            
            try:
                start_page = int(start_input) if start_input else 1
                end_page = int(end_input) if end_input else None
            except ValueError:
                print("✗ Invalid page numbers")
                return
    
    # Get options
    verbose = input("\nVerbose output? (y/n) [default: n]: ").strip().lower() == 'y'
    skip_existing = input("Skip already downloaded posts? (y/n) [default: y]: ").strip().lower() != 'n'
    no_thumbnails = input("Skip thumbnail downloads? (y/n) [default: n]: ").strip().lower() == 'y'
    
    # Run scraper
    scraper = KgirlsScraper(
        verbose=verbose,
        skip_existing=skip_existing,
        no_thumbnails=no_thumbnails
    )
    
    scraper.run(url, page_mode, start_page, end_page)


def main():
    """Main entry point with argument parsing."""
    parser = argparse.ArgumentParser(
        description='kgirls.net Media Scraper - Download posts with media content',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Single post
  %(prog)s -u "https://www.kgirls.net/ggor/533949"
  
  # Board page with all pages
  %(prog)s -u "https://www.kgirls.net/stars" -p all
  
  # Page range with verbose output
  %(prog)s -u "https://www.kgirls.net/mgall" -p range --start 1 --end 5 -v
  
  # Interactive menu
  %(prog)s -i
  
  # Show database statistics
  %(prog)s --list-stats
        """
    )
    
    # Main arguments
    parser.add_argument('-u', '--url', help='Starting URL (post or board/list page)')
    parser.add_argument('-p', '--page-mode', choices=['single', 'first', 'all', 'range', 'prompt'],
                       default='single', help='Pagination mode (default: single)')
    parser.add_argument('--start', type=int, default=1, help='Starting page for range mode')
    parser.add_argument('--end', type=int, help='Ending page for range mode')
    
    # Options
    parser.add_argument('-v', '--verbose', action='store_true', help='Enable verbose output')
    parser.add_argument('-q', '--quiet', action='store_true', help='Suppress non-error output')
    parser.add_argument('-s', '--skip-existing', action='store_true', default=True,
                       help='Skip posts already in database (default: enabled)')
    parser.add_argument('-f', '--force-redownload', action='store_true',
                       help='Re-download posts even if they exist')
    parser.add_argument('--no-thumbnails', action='store_true', help='Skip thumbnail downloads')
    parser.add_argument('-o', '--output', help='Custom output directory')
    
    # Modes
    parser.add_argument('-i', '--interactive', action='store_true',
                       help='Launch interactive menu')
    parser.add_argument('--list-stats', action='store_true',
                       help='Display database statistics and exit')
    parser.add_argument('--retry-failed', action='store_true',
                       help='Re-attempt downloads for failed posts')
    
    args = parser.parse_args()
    
    # Handle special modes
    if args.list_stats:
        db = DatabaseManager()
        db.print_statistics()
        return 0
    
    if args.interactive:
        interactive_menu()
        return 0
    
    if args.retry_failed:
        print("✗ Retry failed feature not yet implemented")
        return 1
    
    # Validate URL requirement
    if not args.url:
        parser.print_help()
        print("\n✗ Error: --url is required (or use --interactive)")
        return 1
    
    # Configure verbosity
    if args.quiet:
        sys.stdout = open(os.devnull, 'w')
    
    # Initialize scraper
    scraper = KgirlsScraper(
        verbose=args.verbose,
        skip_existing=not args.force_redownload,
        no_thumbnails=args.no_thumbnails,
        output_dir=args.output
    )
    
    # Run
    try:
        success = scraper.run(
            url=args.url,
            page_mode=args.page_mode,
            start_page=args.start,
            end_page=args.end
        )
        
        return 0 if success else 1
    
    except KeyboardInterrupt:
        print("\n\n⚠ Interrupted by user")
        return 130
    except Exception as e:
        print(f"\n✗ Fatal error: {e}")
        if args.verbose:
            import traceback
            traceback.print_exc()
        return 1


if __name__ == "__main__":
    sys.exit(main())
