"""
Database Manager Module - JSON Persistence
Handles reading and writing the database.json file for tracking downloads.
"""

import json
import os
from datetime import datetime
import sys

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import DATABASE_FILE, DOWNLOAD_DIR


class DatabaseManager:
    """Manager for the JSON database of downloaded posts."""
    
    def __init__(self, db_path=None):
        """
        Initialize the database manager.
        
        Args:
            db_path (str): Path to the database file (defaults to DATABASE_FILE from config)
        """
        self.db_path = db_path or DATABASE_FILE
        self.ensure_database_exists()
    
    def ensure_database_exists(self):
        """Create the database file and directory if they don't exist."""
        # Create directory if needed
        os.makedirs(os.path.dirname(self.db_path), exist_ok=True)
        
        # Create empty database if it doesn't exist
        if not os.path.exists(self.db_path):
            self.save_database([])
            print(f"✓ Created new database: {self.db_path}")
    
    def load_database(self):
        """
        Load the database from JSON file.
        
        Returns:
            list: List of post records
        """
        try:
            with open(self.db_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return data
        except FileNotFoundError:
            print(f"⚠ Database file not found, creating new one")
            return []
        except json.JSONDecodeError as e:
            print(f"✗ Error parsing database JSON: {e}")
            print(f"⚠ Creating backup and starting fresh")
            # Backup corrupted file
            backup_path = f"{self.db_path}.backup"
            if os.path.exists(self.db_path):
                os.rename(self.db_path, backup_path)
                print(f"✓ Corrupted database backed up to: {backup_path}")
            return []
    
    def save_database(self, data):
        """
        Save the database to JSON file.
        
        Args:
            data (list): List of post records to save
        """
        try:
            with open(self.db_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"✗ Error saving database: {e}")
    
    def post_exists(self, url):
        """
        Check if a post URL already exists in the database.
        
        Args:
            url (str): The post URL to check
            
        Returns:
            bool: True if post exists, False otherwise
        """
        database = self.load_database()
        return any(post.get('url') == url for post in database)
    
    def get_post(self, url):
        """
        Retrieve a post record by URL.
        
        Args:
            url (str): The post URL to find
            
        Returns:
            dict: Post record, or None if not found
        """
        database = self.load_database()
        for post in database:
            if post.get('url') == url:
                return post
        return None
    
    def add_post(self, post_data, download_results=None, local_directory=None, thumbnails=None):
        """
        Add a new post to the database.
        
        Args:
            post_data (dict): Post data from scraper
            download_results (dict): Results from downloader with local paths
            local_directory (str): Local directory path where files are stored
            thumbnails (list): List of local paths to thumbnail files
            
        Returns:
            bool: True if added successfully
        """
        database = self.load_database()
        
        # Check if post already exists
        if self.post_exists(post_data.get('url')):
            print(f"⚠ Post already exists in database: {post_data.get('url')}")
            return False
        
        # Prepare the record
        record = {
            'url': post_data.get('url'),
            'original_title': post_data.get('original_title'),
            'translated_title': post_data.get('translated_title'),
            'category': post_data.get('category'),
            'translated_category': post_data.get('translated_category'),
            'post_date': post_data.get('post_date'),
            'likes': post_data.get('likes'),
            'post_description': post_data.get('post_description'),
            'translated_description': post_data.get('translated_description'),
            'local_directory': local_directory,
            'thumbnails': thumbnails if thumbnails is not None else [],
            'download_timestamp': datetime.now().isoformat(),
            'media': []
        }
        
        # Add media information if download results provided
        if download_results:
            for i, url in enumerate(post_data.get('media_urls', [])):
                media_entry = {
                    'remote_url': url,
                    'local_path': download_results.get('success', [])[i] if i < len(download_results.get('success', [])) else None
                }
                record['media'].append(media_entry)
        else:
            # Just store URLs without local paths
            for url in post_data.get('media_urls', []):
                record['media'].append({
                    'remote_url': url,
                    'local_path': None
                })
        
        # Add to database
        database.append(record)
        self.save_database(database)
        
        print(f"✓ Added post to database: {record['translated_title'][:50]}...")
        return True
    
    def update_post(self, url, updates):
        """
        Update an existing post in the database.
        
        Args:
            url (str): URL of the post to update
            updates (dict): Dictionary of fields to update
            
        Returns:
            bool: True if updated successfully
        """
        database = self.load_database()
        
        for i, post in enumerate(database):
            if post.get('url') == url:
                database[i].update(updates)
                self.save_database(database)
                print(f"✓ Updated post: {url}")
                return True
        
        print(f"⚠ Post not found for update: {url}")
        return False
    
    def get_statistics(self):
        """
        Get statistics about the database.
        
        Returns:
            dict: Statistics including total posts, total media files, etc.
        """
        database = self.load_database()
        
        total_posts = len(database)
        total_media = sum(len(post.get('media', [])) for post in database)
        total_likes = sum(post.get('likes', 0) for post in database)
        
        return {
            'total_posts': total_posts,
            'total_media': total_media,
            'total_likes': total_likes,
            'database_path': self.db_path
        }
    
    def print_statistics(self):
        """Print database statistics."""
        stats = self.get_statistics()
        
        print("\n" + "=" * 60)
        print("DATABASE STATISTICS")
        print("=" * 60)
        print(f"Total posts: {stats['total_posts']}")
        print(f"Total media files: {stats['total_media']}")
        print(f"Total likes: {stats['total_likes']}")
        print(f"Database location: {stats['database_path']}")
        print("=" * 60 + "\n")
    
    def migrate_add_thumbnails_field(self):
        """
        Migrate existing database entries to add thumbnails field.
        Identifies thumbnail files by checking for 'thumbnail' in the filename.
        
        Returns:
            int: Number of posts updated
        """
        database = self.load_database()
        modified_count = 0
        
        for post in database:
            # Skip if thumbnails field already exists
            if "thumbnails" in post:
                continue
            
            # Initialize thumbnails array
            thumbnails = []
            
            # Check if there's a standalone thumbnail file in the directory
            local_dir = post.get("local_directory", "")
            if local_dir and os.path.exists(local_dir):
                thumbnail_path = os.path.join(local_dir, "thumbnail.jpg")
                if os.path.exists(thumbnail_path):
                    thumbnails.append(thumbnail_path)
            
            # Add thumbnails field
            post["thumbnails"] = thumbnails
            modified_count += 1
        
        if modified_count > 0:
            self.save_database(database)
            print(f"✓ Migrated {modified_count} posts to include thumbnails field")
        
        return modified_count


# Test function
def test_database_manager():
    """Test the database manager."""
    print("=" * 60)
    print("DATABASE MANAGER TEST")
    print("=" * 60)
    
    # Use a test database
    test_db_path = os.path.join(DOWNLOAD_DIR, "test_database.json")
    db = DatabaseManager(test_db_path)
    
    # Test adding a post
    test_post = {
        'url': 'https://www.kgirls.net/test/123',
        'original_title': '테스트 포스트',
        'translated_title': 'Test Post',
        'category': '테스트',
        'translated_category': 'Test',
        'post_date': '2024.01.01 00:00',
        'likes': 100,
        'post_description': '테스트 설명',
        'translated_description': 'Test description',
        'media_urls': ['https://example.com/video1.mp4', 'https://example.com/image1.jpg']
    }
    
    print("\nAdding test post...")
    test_directory = os.path.join(DOWNLOAD_DIR, "Test_Post")
    db.add_post(test_post, local_directory=test_directory)
    
    print("\nChecking if post exists...")
    exists = db.post_exists(test_post['url'])
    print(f"Post exists: {exists}")
    
    print("\nRetrieving post...")
    retrieved = db.get_post(test_post['url'])
    if retrieved:
        print(f"✓ Retrieved post: {retrieved['translated_title']}")
    
    db.print_statistics()
    
    print("\n✓ Database manager test complete!")
    print(f"Test database created at: {test_db_path}")
    print("=" * 60)


if __name__ == "__main__":
    test_database_manager()
