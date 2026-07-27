# Project Structure: kgirls Scraper

Based on the implementation phases outlined in the plan, here is the recommended project structure.

## Directory Layout

```text
kgirls/
├── main.py                     # Entry point: Orchestrates the scraping process
├── config.py                   # Configuration: Constants, paths, cookies/headers
├── requirements.txt            # Dependencies: requests, beautifulsoup4, googletrans, etc.
├── data/                       # Output Directory (as defined in plan)
│   ├── database.json           # Metadata persistence
│   └── [Post Directories]/     # Downloaded content
│
├── modules/                    # Core Logic Modules
│   ├── __init__.py
│   ├── crawler.py              # Phase 2: Page discovery & pagination
│   ├── scraper.py              # Phase 1: Post parsing & extraction
│   └── downloader.py           # Phase 3: Media downloading & file management
│
└── utils/                      # Helper Utilities
    ├── __init__.py
    ├── database_manager.py     # JSON database reading/writing operations
    └── text_utils.py           # Title translation & string sanitization
```

## Module Responsibilities

### 1. Root Files
*   **`main.py`**: The command-line interface or runner. It initializes the database, calls the crawler to get links, loops through links to scrape data, and passes media to the downloader.
*   **`config.py`**: Central place for `BASE_URL`, `DOWNLOAD_PATH`, user-agent headers, and retry settings.

### 2. `modules/`
*   **`scraper.py`**: Contains the `PostScraper` class.
    *   `fetch_page(url)`: Fetches HTML content with error handling and UTF-8 encoding.
    *   `parse_post(url)`: Returns a dictionary with title, date, likes, description, and media URLs.
    *   `scrape_post(url)`: Complete workflow combining fetch and parse operations.
*   **`crawler.py`**: Contains the `PageCrawler` class.
    *   `detect_page_type(page_url)`: Identifies if page is board/list/search type.
    *   `get_post_links(page_url)`: Returns list of post URLs from board/list pages with thumbnails.
    *   `extract_thumbnails(page_html)`: Extracts thumbnail URLs for each post.
    *   `get_pagination_info(page_url)`: Returns available pages and next page URL.
    *   `upgrade_thumbnail_resolution(thumbnail_url)`: Attempts to get higher resolution thumbnails.
*   **`downloader.py`**: Contains the `MediaDownloader` class.
    *   `download_file(url, folder_path, filename)`: Downloads single file with streaming and retries.
    *   `download_media_list(media_urls, destination_path)`: Batch downloads with progress tracking.

### 3. `utils/`
*   **`database_manager.py`**: Handles loading and saving `database.json`. Prevents race conditions and ensures data integrity.
    *   `load_database()`: Reads JSON file with error handling and backup for corrupted files.
    *   `save_database(data)`: Writes JSON with UTF-8 encoding for Korean text.
    *   `post_exists(url)`: Checks if post URL is already in database.
    *   `add_post(post_data, download_results, local_directory)`: Adds new post with all metadata.
    *   `get_statistics()`: Returns database stats (total posts, media files, likes).
*   **`text_utils.py`**:
    *   `sanitize_filename(name)`: Removes illegal characters and limits length for safe folder/file names.
    *   `translate_text(korean_text)`: Korean to English translation using deep-translator.
    *   `translate_post_data(post_dict)`: Batch translates title, category, and description fields.
