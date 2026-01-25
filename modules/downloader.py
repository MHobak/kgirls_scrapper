"""
Media Downloader Module - Phase 5: Media Downloads
Handles downloading video and image files efficiently with error handling.
"""

import os
import requests
import time
from urllib.parse import urlparse
import sys

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import HEADERS, TIMEOUT, DOWNLOAD_DIR


class MediaDownloader:
    """Downloader for media files with streaming and error handling."""
    
    def __init__(self, max_retries=3, chunk_size=8192):
        """
        Initialize the downloader.
        
        Args:
            max_retries (int): Maximum number of retry attempts for failed downloads
            chunk_size (int): Size of chunks for streaming download (in bytes)
        """
        self.session = requests.Session()
        self.session.headers.update(HEADERS)
        self.max_retries = max_retries
        self.chunk_size = chunk_size
    
    def download_file(self, url, destination_path, filename=None):
        """
        Download a file from URL to destination with streaming and retries.
        
        Args:
            url (str): The URL of the file to download
            destination_path (str): Directory where the file should be saved
            filename (str): Optional custom filename (if None, extracts from URL)
            
        Returns:
            str: Full path to the downloaded file, or None if download failed
        """
        # Create destination directory if it doesn't exist
        os.makedirs(destination_path, exist_ok=True)
        
        # Determine filename
        if not filename:
            parsed_url = urlparse(url)
            filename = os.path.basename(parsed_url.path)
            if not filename:
                filename = 'file'
        
        full_path = os.path.join(destination_path, filename)
        
        # Check if file already exists
        if os.path.exists(full_path):
            file_size = os.path.getsize(full_path)
            print(f"⊘ File already exists: {filename} ({file_size} bytes)")
            return full_path
        
        # Download with retries
        for attempt in range(1, self.max_retries + 1):
            try:
                print(f"⬇ Downloading: {filename} (attempt {attempt}/{self.max_retries})")
                
                # Stream the download
                response = self.session.get(url, timeout=TIMEOUT, stream=True)
                response.raise_for_status()
                
                # Get file size if available
                total_size = int(response.headers.get('content-length', 0))
                
                # Download in chunks
                downloaded_size = 0
                start_time = time.time()
                
                with open(full_path, 'wb') as f:
                    for chunk in response.iter_content(chunk_size=self.chunk_size):
                        if chunk:
                            f.write(chunk)
                            downloaded_size += len(chunk)
                            
                            # Show progress for large files
                            if total_size > 0 and downloaded_size % (self.chunk_size * 100) == 0:
                                progress = (downloaded_size / total_size) * 100
                                print(f"  Progress: {progress:.1f}% ({downloaded_size}/{total_size} bytes)", end='\r')
                
                elapsed_time = time.time() - start_time
                download_speed = downloaded_size / elapsed_time / 1024 if elapsed_time > 0 else 0
                
                print(f"\n✓ Downloaded: {filename} ({downloaded_size} bytes, {download_speed:.1f} KB/s)")
                return full_path
                
            except requests.exceptions.Timeout:
                print(f"✗ Timeout error on attempt {attempt}")
                if attempt == self.max_retries:
                    print(f"✗ Failed after {self.max_retries} attempts: {filename}")
                    return None
                time.sleep(2 ** attempt)  # Exponential backoff
                
            except requests.exceptions.HTTPError as e:
                print(f"✗ HTTP Error {e.response.status_code} on attempt {attempt}")
                if e.response.status_code == 404:
                    print(f"✗ File not found (404): {url}")
                    return None
                if attempt == self.max_retries:
                    return None
                time.sleep(2 ** attempt)
                
            except requests.exceptions.ConnectionError:
                print(f"✗ Connection error on attempt {attempt}")
                if attempt == self.max_retries:
                    return None
                time.sleep(2 ** attempt)
                
            except Exception as e:
                print(f"✗ Unexpected error: {type(e).__name__}: {e}")
                if attempt == self.max_retries:
                    return None
                time.sleep(2 ** attempt)
        
        return None
    
    def download_media_list(self, media_urls, destination_path):
        """
        Download multiple media files to a destination folder.
        
        Args:
            media_urls (list): List of URLs to download
            destination_path (str): Directory where files should be saved
            
        Returns:
            dict: Results with 'success', 'failed', and 'skipped' lists
        """
        results = {
            'success': [],
            'failed': [],
            'skipped': []
        }
        
        print(f"\n{'=' * 60}")
        print(f"DOWNLOADING {len(media_urls)} FILES")
        print(f"{'=' * 60}\n")
        
        for i, url in enumerate(media_urls, 1):
            print(f"[{i}/{len(media_urls)}] ", end='')
            
            # Generate filename based on type
            ext = os.path.splitext(urlparse(url).path)[1].lower()
            if not ext or ext not in ['.mp4', '.jpg', '.jpeg', '.png', '.gif', '.webm', '.webp']:
                # Try to guess from URL
                if 'mp4' in url.lower():
                    ext = '.mp4'
                else:
                    ext = '.jpg'
            
            # Count existing files to generate sequential names
            if ext in ['.mp4', '.webm']:
                prefix = 'video'
            else:
                prefix = 'image'
            
            filename = f"{prefix}_{i:02d}{ext}"
            
            result = self.download_file(url, destination_path, filename)
            
            if result:
                if os.path.exists(result) and os.path.getsize(result) > 0:
                    if "already exists" in str(result):
                        results['skipped'].append(result)
                    else:
                        results['success'].append(result)
                else:
                    results['failed'].append(url)
            else:
                results['failed'].append(url)
            
            # Small delay between downloads to be polite
            if i < len(media_urls):
                time.sleep(0.5)
        
        print(f"\n{'=' * 60}")
        print(f"DOWNLOAD SUMMARY")
        print(f"{'=' * 60}")
        print(f"✓ Successful: {len(results['success'])}")
        print(f"⊘ Skipped: {len(results['skipped'])}")
        print(f"✗ Failed: {len(results['failed'])}")
        print(f"{'=' * 60}\n")
        
        return results


# Test function
def test_downloader():
    """Test the downloader with a sample URL."""
    print("=" * 60)
    print("MEDIA DOWNLOADER TEST")
    print("=" * 60)
    
    downloader = MediaDownloader()
    
    # Test with a small image URL (placeholder)
    test_url = "https://via.placeholder.com/150"
    test_destination = os.path.join(DOWNLOAD_DIR, "test_download")
    
    print(f"\nTest download to: {test_destination}")
    result = downloader.download_file(test_url, test_destination, "test_image.png")
    
    if result:
        print(f"\n✓ Test successful! File saved to: {result}")
    else:
        print("\n✗ Test failed!")
    
    print("=" * 60)


if __name__ == "__main__":
    test_downloader()
