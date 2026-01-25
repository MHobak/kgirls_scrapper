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
    *   `parse_post(url)`: Returns a dictionary with title, date, metrics, and media URLs.
*   **`crawler.py`**: Contains the `PageCrawler` class.
    *   `get_post_links(page_url)`: Returns a list of post URLs from a board page.
    *   `get_next_page(page_url)`: Determines the URL for the next page.
*   **`downloader.py`**: Contains logic to download files.
    *   `download_file(url, folder_path)`: Downloads a single file with error handling.

### 3. `utils/`
*   **`database_manager.py`**: Handles loading and saving `database.json`. Prevents race conditions and ensures data integrity.
*   **`text_utils.py`**:
    *   `sanitize_filename(name)`: Removes illegal characters for folder creation.
    *   `translate_title(korean_text)`: Interfacing with a translation library/API.
