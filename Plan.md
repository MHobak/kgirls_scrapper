# Project Plan: kgirls.net Media Downloader

## 1. Executive Summary
Develop a robust Python-based web scraper to traverse [kgirls.net](https://www.kgirls.net/), extract post metadata, and download associated media content (images, videos, gifs) into a structured local archive.

## 2. Output Specifications

### 2.1 File Organization & Structure
The system will generate a local file structure organized by post:

```text
kgirls/
├── database.json          # Master record (metadata database)
├── [Post_Title_1]/        # Directory named after the post title
│   ├── image_01.jpg
│   ├── video_02.mp4
│   └── ...
├── [Post_Title_2]/
│   └── ...
```

### 2.2 JSON Database Schema
The `database.json` file will serve as a persistent history of downloaded content. Each entry must track:

*   **Metadata**:
    *   `original_title`: Korean title from the website.
    *   `translated_title`: English translation of the title.
    *   `category`: Post category (if available).
    *   `translated_category`: English translation of the category.
    *   `post_date`: Date published.
    *   `url`: Source URL.
    *   `likes`: Like count.
    *   `post_description`: Text content of the post (if available).
    *   `translated_description`: English translation of the description.
*   **Media**:
    *   List of media objects containing `remote_url` and `local_path`.
*   **System**:
    *   `download_timestamp`: When the scrape occurred.

## 3. Implementation Modules

### Phase 1: Post Scraper (Extraction Logic)
**Goal:** Create a module to parse a single post page.
*   **Input:** Post URL (e.g., `https://www.kgirls.net/ggor/533949`).
*   **Responsibilities:**
    *   Fetch HTML content.
    *   Extract Title, Category (optional), Date, and Like count.
    *   Extract post description text.
    *   Identify all relevant media file URLs (images, videos) within the post content.
    *   **Feature:** Translate Korean text (title, category, description) to English for better folder naming/readability.

### Phase 2: Page Crawler (Discovery Logic)
**Goal:** Identify posts to scrape from a list or feed.
*   **Input:** Page/Board URL (e.g., `https://www.kgirls.net/stars?page=2`).
*   **Responsibilities:**
    *   Target the specific HTML container holding the post list.
    *   Extract hyperlinks to individual posts.
    *   Support pagination traversal (Next Page).

### Phase 3: Media Downloader & Manager
**Goal:** Handle binary file operations and storage.
*   **Responsibilities:**
    *   Create directories based on sanitized titles.
    *   Download binary content from media URLs.
    *   Update the `database.json` record.
    *   **Skip Logic:** Check if a post/file has already been downloaded to avoid duplication.
    *   Error handling for network issues, retries, and logging.
    *   Resume interrupted downloads where feasible.
