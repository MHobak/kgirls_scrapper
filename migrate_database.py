#!/usr/bin/env python3
"""
Database Migration Script
Adds the 'thumbnails' field to existing database entries.
"""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from utils.database_manager import DatabaseManager
from config import DATABASE_FILE


def main():
    """Run the migration."""
    print("=" * 60)
    print("DATABASE MIGRATION: Add Thumbnails Field")
    print("=" * 60)
    print()
    
    # Initialize database manager
    db = DatabaseManager(DATABASE_FILE)
    
    # Get current stats
    print("Current database statistics:")
    db.print_statistics()
    
    # Run migration
    print("\nRunning migration...")
    updated_count = db.migrate_add_thumbnails_field()
    
    if updated_count > 0:
        print(f"\n✓ Migration complete: {updated_count} posts updated")
        print("\nUpdated database statistics:")
        db.print_statistics()
    else:
        print("\n✓ No migration needed - all posts already have thumbnails field")
    
    print("=" * 60)


if __name__ == "__main__":
    main()
