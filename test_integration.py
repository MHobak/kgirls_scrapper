"""
Integration Test - Complete Workflow
Tests scraping, translating, downloading, and database operations.
"""

import sys
import os

# Add project to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from modules.scraper import PostScraper
from modules.downloader import MediaDownloader
from utils.database_manager import DatabaseManager
from utils.text_utils import sanitize_filename
from config import DOWNLOAD_DIR

def test_complete_workflow():
    """Test the complete workflow from scraping to downloading."""
    
    print("\n" + "=" * 70)
    print("INTEGRATION TEST - COMPLETE WORKFLOW")
    print("=" * 70)
    
    # Test URL
    test_url = "https://www.kgirls.net/ggor/533949"
    print(f"\n📋 Test URL: {test_url}\n")
    
    # Step 1: Initialize components
    print("=" * 70)
    print("STEP 1: Initialize components")
    print("=" * 70)
    scraper = PostScraper()
    downloader = MediaDownloader()
    db = DatabaseManager()
    print("✓ All components initialized\n")
    
    # Step 2: Check if post already exists in database
    print("=" * 70)
    print("STEP 2: Check database for existing post")
    print("=" * 70)
    if db.post_exists(test_url):
        print(f"⚠ Post already exists in database!")
        existing = db.get_post(test_url)
        print(f"   Title: {existing.get('translated_title')}")
        print(f"   Date: {existing.get('post_date')}")
        print(f"   Media files: {len(existing.get('media', []))}")
        print("\n⚠ Skipping download (already in database)")
        return
    print("✓ Post not in database, proceeding...\n")
    
    # Step 3: Scrape post data
    print("=" * 70)
    print("STEP 3: Scrape post data")
    print("=" * 70)
    post_data = scraper.scrape_post(test_url)
    
    if not post_data:
        print("✗ Failed to scrape post")
        return
    
    print(f"✓ Scraped successfully:")
    print(f"   Original Title: {post_data['original_title']}")
    print(f"   Translated Title: {post_data['translated_title']}")
    print(f"   Category: {post_data['translated_category']}")
    print(f"   Date: {post_data['post_date']}")
    print(f"   Likes: {post_data['likes']}")
    print(f"   Media URLs: {len(post_data['media_urls'])}")
    print(f"   Description: {post_data['translated_description'][:100]}...")
    print()
    
    # Step 4: Prepare download folder
    print("=" * 70)
    print("STEP 4: Prepare download folder")
    print("=" * 70)
    safe_title = sanitize_filename(post_data['translated_title'])
    download_folder = os.path.join(DOWNLOAD_DIR, safe_title)
    os.makedirs(download_folder, exist_ok=True)
    print(f"✓ Download folder: {download_folder}\n")
    
    # Step 5: Download media files
    print("=" * 70)
    print("STEP 5: Download media files")
    print("=" * 70)
    print(f"Downloading {len(post_data['media_urls'])} media files...\n")
    
    results = downloader.download_media_list(
        media_urls=post_data['media_urls'],
        destination_path=download_folder
    )
    
    print(f"\n✓ Download complete:")
    print(f"   Successful: {len(results['success'])}")
    print(f"   Failed: {len(results['failed'])}")
    print(f"   Skipped: {len(results['skipped'])}")
    print()
    
    # Step 6: Save to database
    print("=" * 70)
    print("STEP 6: Save to database")
    print("=" * 70)
    
    # Update media_urls in post_data with local paths
    post_data_with_paths = post_data.copy()
    
    success = db.add_post(post_data, results, local_directory=download_folder)
    
    if success:
        print("✓ Post saved to database")
    else:
        print("✗ Failed to save post to database")
    print()
    
    # Step 7: Display statistics
    print("=" * 70)
    print("STEP 7: Database statistics")
    print("=" * 70)
    db.print_statistics()
    
    print("=" * 70)
    print("✓ INTEGRATION TEST COMPLETE!")
    print("=" * 70)
    print()


if __name__ == "__main__":
    test_complete_workflow()
