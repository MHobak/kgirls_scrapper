# Test Suite Documentation

This document describes the structure and test cases implemented for the kgirls web scraper project.

## Overview

| Category | Test File | Tests | Coverage |
|----------|-----------|-------|----------|
| Unit Tests | `test_scraper.py` | 17 | PostScraper module |
| Unit Tests | `test_crawler.py` | 16 | PageCrawler module |
| Unit Tests | `test_downloader.py` | 15 | MediaDownloader module |
| Unit Tests | `test_database.py` | 17 | DatabaseManager module |
| Unit Tests | `test_text_utils.py` | 20 | Text utilities |
| Integration | `test_integration.py` | 10 | Full workflows with mocks |
| E2E | `test_e2e.py` | 21 | Live website tests |
| **Total** | **7 files** | **116** | |

## Directory Structure

```
tests/
├── __init__.py              # Package init
├── conftest.py              # Shared fixtures and configuration
├── fixtures/                # HTML fixture files
│   ├── single_post.html     # Sample single post page
│   ├── board_page.html      # Sample board/gallery page
│   ├── list_page.html       # Sample list page
│   └── search_page.html     # Sample search results page
├── test_scraper.py          # PostScraper unit tests
├── test_crawler.py          # PageCrawler unit tests
├── test_downloader.py       # MediaDownloader unit tests
├── test_database.py         # DatabaseManager unit tests
├── test_text_utils.py       # Text utilities unit tests
├── test_integration.py      # Integration tests
└── test_e2e.py              # End-to-end tests (live website)
```

## Test Markers

Tests are organized using pytest markers for selective execution:

| Marker | Description | Command |
|--------|-------------|---------|
| `@pytest.mark.unit` | Fast unit tests, no network | `pytest -m unit` |
| `@pytest.mark.integration` | Integration tests with mocks | `pytest -m integration` |
| `@pytest.mark.network` | Tests requiring network access | `pytest -m network` |
| `@pytest.mark.slow` | Long-running tests | `pytest -m slow` |

**Default behavior**: Network tests are excluded by default (`-m "not network"`).

---

## Unit Tests

### test_scraper.py (17 tests)

Tests for the `PostScraper` module responsible for scraping individual post pages.

#### TestPostScraperInit (2 tests)
| Test | Description | Scenario |
|------|-------------|----------|
| `test_scraper_creates_session` | Verifies scraper initializes with requests session | Setup |
| `test_scraper_has_headers` | Verifies session has proper User-Agent headers | Setup |

#### TestFetchPage (4 tests)
| Test | Description | Scenario |
|------|-------------|----------|
| `test_fetch_page_success` | Tests successful page fetch | T-001 |
| `test_fetch_page_timeout` | Tests handling of timeout errors | T-011 |
| `test_fetch_page_404` | Tests handling of 404 Not Found errors | T-010 |
| `test_fetch_page_connection_error` | Tests handling of connection errors | Error handling |

#### TestParsePost (6 tests)
| Test | Description | Scenario |
|------|-------------|----------|
| `test_parse_post_extracts_title` | Verifies Korean title extraction | T-001 |
| `test_parse_post_extracts_date` | Verifies post date extraction | T-001 |
| `test_parse_post_extracts_likes` | Verifies like count extraction | T-001 |
| `test_parse_post_extracts_media_urls` | Verifies media URL extraction | T-001 |
| `test_parse_post_stores_url` | Verifies original URL is stored | T-001 |
| `test_parse_post_returns_none_on_fetch_failure` | Verifies None return on failure | Error handling |

#### TestMediaUrlExtraction (3 tests)
| Test | Description | Scenario |
|------|-------------|----------|
| `test_extracts_video_urls` | Tests extraction of video URLs | T-001 |
| `test_extracts_image_urls` | Tests extraction of image URLs | T-001 |
| `test_handles_mixed_media` | Tests handling of mixed video/image content | T-001 |

#### TestErrorHandling (2 tests)
| Test | Description | Scenario |
|------|-------------|----------|
| `test_handles_invalid_url_gracefully` | Tests graceful handling of invalid URLs | T-010 |
| `test_handles_server_error` | Tests handling of 500 server errors | Error handling |

---

### test_crawler.py (16 tests)

Tests for the `PageCrawler` module responsible for crawling board/list pages.

#### TestPageCrawlerInit (2 tests)
| Test | Description | Scenario |
|------|-------------|----------|
| `test_crawler_creates_session` | Verifies crawler initializes with session | Setup |
| `test_crawler_has_headers` | Verifies session has proper headers | Setup |

#### TestDetectPageType (4 tests)
| Test | Description | Scenario |
|------|-------------|----------|
| `test_detect_board_page` | Detects board (gallery) pages with `<ol class="bd_lst">` | T-002 |
| `test_detect_list_page` | Detects list pages with `<ul class="bd_lst">` | T-003 |
| `test_detect_search_page` | Detects search result pages | T-007 |
| `test_detect_unknown_page` | Returns UNKNOWN for unrecognized pages | Error handling |

#### TestExtractPostLinksBoard (4 tests)
| Test | Description | Scenario |
|------|-------------|----------|
| `test_extracts_post_urls` | Extracts post URLs from board pages | T-002 |
| `test_extracts_thumbnails` | Extracts 232x350 thumbnail URLs | T-002 |
| `test_handles_missing_thumbnails` | Handles posts without thumbnails | T-002 |
| `test_handles_empty_board` | Returns empty list for empty board | Error handling |

#### TestExtractPostLinksList (4 tests)
| Test | Description | Scenario |
|------|-------------|----------|
| `test_extracts_post_urls_from_list` | Extracts post URLs from list pages | T-003 |
| `test_extracts_list_thumbnails` | Extracts 100x100 thumbnails from list | T-003 |
| `test_handles_empty_list` | Returns empty list for empty page | Error handling |
| `test_handles_missing_container` | Handles missing list container | Error handling |

#### TestPagination (2 tests)
| Test | Description | Scenario |
|------|-------------|----------|
| `test_extracts_pagination_info` | Extracts current page and total pages | T-004/T-005 |
| `test_generates_page_urls` | Generates URLs for multiple pages | T-006 |

---

### test_downloader.py (15 tests)

Tests for the `MediaDownloader` module responsible for downloading media files.

#### TestMediaDownloaderInit (4 tests)
| Test | Description | Scenario |
|------|-------------|----------|
| `test_downloader_creates_session` | Verifies session creation | Setup |
| `test_downloader_has_max_retries` | Verifies retry configuration | T-011 |
| `test_downloader_has_chunk_size` | Verifies chunk size configuration | Setup |
| `test_custom_config` | Tests custom max_retries and chunk_size | Setup |

#### TestDownloadFile (5 tests)
| Test | Description | Scenario |
|------|-------------|----------|
| `test_download_file_success` | Tests successful file download | T-001 |
| `test_download_file_creates_directory` | Verifies directory auto-creation | T-001 |
| `test_download_file_handles_404` | Handles 404 errors gracefully | T-010 |
| `test_download_file_handles_timeout` | Handles timeout errors | T-011 |
| `test_download_file_with_progress` | Tests progress tracking | T-001 |

#### TestRetryLogic (3 tests)
| Test | Description | Scenario |
|------|-------------|----------|
| `test_retries_on_failure` | Verifies retry attempts | T-011 |
| `test_respects_max_retries` | Does not exceed max retry limit | T-011 |
| `test_succeeds_after_retry` | Succeeds on subsequent attempt | T-011 |

#### TestDownloadMediaList (3 tests)
| Test | Description | Scenario |
|------|-------------|----------|
| `test_downloads_multiple_files` | Downloads list of files | T-001 |
| `test_tracks_success_and_failures` | Tracks success/failed downloads | T-009 |
| `test_returns_statistics` | Returns download statistics | T-014 |

---

### test_database.py (17 tests)

Tests for the `DatabaseManager` module responsible for JSON database operations.

#### TestDatabaseManagerInit (3 tests)
| Test | Description | Scenario |
|------|-------------|----------|
| `test_creates_database_file` | Creates database file on init | Setup |
| `test_creates_directory_if_needed` | Creates parent directories | Setup |
| `test_loads_empty_database` | Returns empty list for new database | Setup |

#### TestLoadAndSave (4 tests)
| Test | Description | Scenario |
|------|-------------|----------|
| `test_save_and_load_data` | Tests save/load cycle | T-008 |
| `test_preserves_unicode` | Preserves Korean characters | T-013 |
| `test_handles_corrupted_json` | Recovers from corrupted JSON | Error handling |
| `test_creates_backup_on_corruption` | Creates backup of corrupted file | Error handling |

#### TestPostExists (2 tests)
| Test | Description | Scenario |
|------|-------------|----------|
| `test_post_exists_returns_true` | Finds existing post by URL | T-008 |
| `test_post_exists_returns_false` | Returns false for missing post | T-008 |

#### TestAddPost (3 tests)
| Test | Description | Scenario |
|------|-------------|----------|
| `test_add_post_success` | Adds new post entry | T-008 |
| `test_add_post_with_media_results` | Saves download results | T-008 |
| `test_add_post_prevents_duplicates` | Prevents duplicate entries | T-008 |

#### TestGetPost (2 tests)
| Test | Description | Scenario |
|------|-------------|----------|
| `test_get_post_by_url` | Retrieves post by URL | T-012 |
| `test_get_post_returns_none` | Returns None for missing post | T-012 |

#### TestUpdatePost (3 tests)
| Test | Description | Scenario |
|------|-------------|----------|
| `test_update_existing_post` | Updates existing post data | T-012 |
| `test_update_preserves_other_fields` | Preserves non-updated fields | T-012 |
| `test_update_nonexistent_returns_false` | Returns false for missing post | T-012 |

---

### test_text_utils.py (20 tests)

Tests for text utilities including filename sanitization and translation.

#### TestSanitizeFilename (8 tests)
| Test | Description | Scenario |
|------|-------------|----------|
| `test_removes_windows_forbidden_chars` | Removes `<>:"/\|?*` characters | T-013 |
| `test_preserves_korean_characters` | Preserves 한글 characters | T-013 |
| `test_replaces_multiple_spaces` | Collapses multiple spaces | T-013 |
| `test_removes_leading_trailing_dots` | Strips leading/trailing dots | T-013 |
| `test_limits_length` | Limits filename to 200 chars | T-013 |
| `test_handles_empty_string` | Returns "untitled" for empty | T-013 |
| `test_handles_none` | Handles None input | T-013 |
| `test_handles_only_forbidden_chars` | Returns "untitled" if all forbidden | T-013 |

#### TestTranslateText (4 tests)
| Test | Description | Scenario |
|------|-------------|----------|
| `test_empty_string_returns_empty` | Returns empty for empty input | T-013 |
| `test_whitespace_only_returns_empty` | Returns empty for whitespace | T-013 |
| `test_korean_translation` | Translates Korean to English | T-013 |
| `test_translation_error_returns_original` | Returns original on API error | T-013 |

#### TestTranslatePostData (5 tests)
| Test | Description | Scenario |
|------|-------------|----------|
| `test_translates_title` | Translates original_title field | T-013 |
| `test_handles_none_input` | Handles None post data | T-013 |
| `test_handles_empty_dict` | Handles empty dictionary | T-013 |
| `test_preserves_original_fields` | Keeps original fields intact | T-013 |
| `test_handles_missing_fields` | Handles missing title field | T-013 |

#### TestFilenameWithKorean (3 tests)
| Test | Description | Scenario |
|------|-------------|----------|
| `test_real_korean_title` | Tests real Korean title sanitization | T-013 |
| `test_mixed_korean_english` | Handles mixed Korean/English | T-013 |
| `test_korean_with_special_chars` | Korean with special characters | T-013 |

---

## Integration Tests

### test_integration.py (10 tests)

Integration tests that verify complete workflows using mocked HTTP responses.

#### TestFullPostDownloadWorkflow (1 test)
| Test | Description | Scenario |
|------|-------------|----------|
| `test_scrape_and_save_post` | Full workflow: scrape → translate → download → save | T-001 |

#### TestBoardPageCrawlWorkflow (1 test)
| Test | Description | Scenario |
|------|-------------|----------|
| `test_crawl_board_page` | Crawl board page and extract posts | T-002 |

#### TestListPageCrawlWorkflow (1 test)
| Test | Description | Scenario |
|------|-------------|----------|
| `test_crawl_list_page` | Crawl list page and extract posts | T-003 |

#### TestDuplicateDetectionWorkflow (2 tests)
| Test | Description | Scenario |
|------|-------------|----------|
| `test_detects_existing_post` | Detects already-downloaded posts | T-008 |
| `test_allows_new_post` | Allows new posts to be added | T-008 |

#### TestThumbnailDownloadWorkflow (2 tests)
| Test | Description | Scenario |
|------|-------------|----------|
| `test_download_thumbnail` | Downloads thumbnail to temp dir | T-009 |
| `test_thumbnail_stored_in_database` | Stores thumbnail path in database | T-009 |

#### TestErrorRecoveryWorkflow (3 tests)
| Test | Description | Scenario |
|------|-------------|----------|
| `test_handles_partial_download_failure` | Continues after partial failures | T-011 |
| `test_logs_failed_downloads` | Records failed downloads | T-011 |
| `test_saves_successful_even_with_failures` | Saves successful downloads | T-011 |

---

## End-to-End Tests

### test_e2e.py (21 tests)

End-to-end tests that hit the live website. **Excluded by default** - run with `pytest -m network`.

> ⚠️ **Warning**: These tests make real network requests and download actual files!

#### TestE2ESinglePost (3 tests)
| Test | Description | Scenario |
|------|-------------|----------|
| `test_full_single_post_workflow` | Complete workflow with real post | T-001 |
| `test_scrape_post_metadata_only` | Scrape metadata without downloading | T-001 |
| `test_translation_accuracy` | Verify translations are meaningful | T-013 |

#### TestE2EBoardPage (2 tests)
| Test | Description | Scenario |
|------|-------------|----------|
| `test_crawl_board_page` | Crawl real board page | T-002 |
| `test_board_pagination_detection` | Detect pagination on real page | T-004 |

#### TestE2EListPage (2 tests)
| Test | Description | Scenario |
|------|-------------|----------|
| `test_crawl_gallery_page` | Crawl gallery page (accepts BOARD or LIST type) | T-003 |
| `test_gallery_page_thumbnail_urls` | Extract real thumbnail URLs | T-003 |

#### TestE2EDuplicateDetection (1 test)
| Test | Description | Scenario |
|------|-------------|----------|
| `test_duplicate_prevention_workflow` | Verify duplicate detection works | T-008 |

#### TestE2EErrorHandling (2 tests)
| Test | Description | Scenario |
|------|-------------|----------|
| `test_invalid_url_handling` | Handle invalid post URLs | T-010 |
| `test_invalid_domain_handling` | Handle unreachable domains | T-010 |

#### TestE2EThumbnailDownload (1 test)
| Test | Description | Scenario |
|------|-------------|----------|
| `test_download_thumbnail` | Download real thumbnail file | T-009 |

#### TestE2ENetworkResilience (1 test)
| Test | Description | Scenario |
|------|-------------|----------|
| `test_multiple_sequential_requests` | Multiple requests without failures | T-011 |

#### TestE2EStatistics (1 test)
| Test | Description | Scenario |
|------|-------------|----------|
| `test_statistics_after_downloads` | Verify download statistics | T-014 |

#### TestE2EFullWorkflow (1 test)
| Test | Description | Scenario |
|------|-------------|----------|
| `test_board_to_post_workflow` | Complete board → post workflow | T-001, T-002 |

#### Legacy Compatibility Tests (7 tests)
| Test | Description | Scenario |
|------|-------------|----------|
| `TestLiveSinglePost::test_scrape_real_post` | Scrape real post | T-001 |
| `TestLiveBoardPage::test_crawl_real_board` | Crawl real board | T-002 |
| `TestLiveListPage::test_crawl_real_gallery` | Crawl real gallery | T-003 |
| `TestLiveDownload::test_download_real_thumbnail` | Download real file | T-009 |
| `TestFullE2EWorkflow::test_complete_single_post_workflow` | Full workflow (skipped) | T-001 |
| `TestNetworkResilience::test_handles_invalid_url` | Invalid URL handling | T-010 |
| `TestNetworkResilience::test_handles_connection_to_invalid_domain` | Invalid domain handling | T-010 |

---

## Shared Fixtures (conftest.py)

### Path Fixtures
| Fixture | Description |
|---------|-------------|
| `fixtures_dir` | Path to test fixtures directory |
| `temp_download_dir` | Temporary directory for downloads (auto-cleanup) |
| `temp_db_path` | Temporary database file path |

### HTML Fixtures
| Fixture | Description |
|---------|-------------|
| `single_post_html` | Sample single post page HTML |
| `board_page_html` | Sample board/gallery page HTML |
| `list_page_html` | Sample list page HTML |
| `search_page_html` | Sample search results page HTML |
| `empty_page_html` | Empty page with no posts |

### Module Fixtures
| Fixture | Description |
|---------|-------------|
| `scraper` | PostScraper instance |
| `crawler` | PageCrawler instance |
| `downloader` | MediaDownloader instance |
| `database` | DatabaseManager instance with temp path |

### Mock Helpers
| Fixture | Description |
|---------|-------------|
| `mock_response` | Factory for creating mock HTTP responses |
| `sample_post_data` | Sample post data dictionary |

---

## Running Tests

### Run All Tests (excluding network)
```bash
pytest tests/ -v
```

### Run Unit Tests Only
```bash
pytest tests/ -m unit -v
```

### Run Integration Tests Only
```bash
pytest tests/ -m integration -v
```

### Run E2E/Network Tests
```bash
pytest tests/ -m network -v
```

### Run with Coverage
```bash
pytest tests/ --cov=. --cov-report=html -v
```

### Run Specific Test File
```bash
pytest tests/test_scraper.py -v
```

### Run Specific Test Class
```bash
pytest tests/test_scraper.py::TestParsePost -v
```

### Run Specific Test
```bash
pytest tests/test_e2e.py::TestE2ESinglePost::test_full_single_post_workflow -m network -v
```

---

## Test Scenario Mapping

| Scenario | Description | Test Files |
|----------|-------------|------------|
| T-001 | Single Post Download | test_scraper.py, test_downloader.py, test_integration.py, test_e2e.py |
| T-002 | Board Page Crawl | test_crawler.py, test_integration.py, test_e2e.py |
| T-003 | List Page Crawl | test_crawler.py, test_integration.py, test_e2e.py |
| T-004 | Pagination - Prompt Mode | test_crawler.py |
| T-005 | Pagination - Auto Mode | test_crawler.py |
| T-006 | Pagination - Range Mode | test_crawler.py |
| T-007 | Search Results | test_crawler.py |
| T-008 | Duplicate Detection | test_database.py, test_integration.py, test_e2e.py |
| T-009 | Thumbnail Downloads | test_downloader.py, test_integration.py, test_e2e.py |
| T-010 | Invalid URL Handling | test_scraper.py, test_downloader.py, test_e2e.py |
| T-011 | Network Error Recovery | test_scraper.py, test_downloader.py, test_integration.py, test_e2e.py |
| T-012 | Database Operations | test_database.py |
| T-013 | Korean Text & Translation | test_text_utils.py, test_database.py, test_e2e.py |
| T-014 | Download Statistics | test_downloader.py, test_e2e.py |
| T-015 | Ctrl+C Interruption | (Manual testing) |

---

## Coverage Report

Current test coverage (as of last run):

| Module | Coverage |
|--------|----------|
| `modules/downloader.py` | 71% |
| `utils/text_utils.py` | 67% |
| `utils/database_manager.py` | 66% |
| `modules/scraper.py` | 49% |
| `modules/crawler.py` | 35% |
| **Overall** | **52%** |

To generate a detailed coverage report:
```bash
pytest tests/ --cov=. --cov-report=html
open htmlcov/index.html
```
