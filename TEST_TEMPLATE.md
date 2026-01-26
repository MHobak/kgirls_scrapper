# Test Scenarios Template

## How to Use This Template

1. Copy a test scenario section below
2. Fill in your specific URL and expected values
3. Run the command and document actual results
4. Mark as ✅ PASS or ❌ FAIL with notes

---

## Test Scenario Format

### Test ID: [T-XXX]

**Test Name:** Single post download

**Test Type:** Single Post

**Priority:** High

**Purpose:**
The purpose of this test is to verify that the scraper can successfully download a single post, extract all required metadata, download associated media files, and store everything correctly in the database.

**Prerequisites:**
- [x] Virtual environment activated
- [x] Dependencies installed
- [ ] Database backed up (if testing with existing data)
- [x] Internet connection stable

**Test URL:**
```
https://www.kgirls.net/ggor/533949
```

**Command:**
```bash
main.py -u "https://www.kgirls.net/ggor/533949"
```

**Expected Behavior:**

1. The scraper successfully downloads the single post at the specified URL
2. All metadata fields (title, category, date, likes, description) are accurately extracted
3. All associated media files (videos, images) are downloaded and saved correctly

**Success Criteria:**

- [x] [Criterion 1]
- [x] [Criterion 2]
- [x] [Criterion 3]

**Expected Data:**

| Field | Expected Value |
|-------|----------------|
| Post Title (KR) | [Korean title] |
| Post Title (EN) | [Translated title] |
| Category | [Category name] |
| Date | [YYYY.MM.DD HH:MM] |
| Likes | [Number] |
| Media Count | [Number] |
| Media Types | [X videos, Y images] |

**Actual Results:**

- **Status:** [ ] ✅ PASS | [ ] ❌ FAIL | [ ] ⚠️ PARTIAL
- **Date Tested:** [YYYY-MM-DD HH:MM]
- **Test Duration:** [Time taken]
- **Files Downloaded:** [Actual count]
- **Database Entry:** [ ] Created | [ ] Updated | [ ] Skipped

**Notes:**
[Any observations, issues, or deviations from expected behavior]

---

## Pre-Defined Test Scenarios

### T-001: Single Post - Basic Scraping

**Test Name:** Single Post Download (Videos + Image)

**Test Type:** Single Post

**Priority:** High

**Purpose:**
Verify basic scraping functionality: extract metadata, download media files, save to database

**Prerequisites:**
- [ ] Virtual environment activated
- [ ] Fresh database or backup existing
- [ ] Sufficient disk space

**Test URL:**
```
[YOUR URL HERE - Example: https://www.kgirls.net/ggor/XXXXXX]
```

**Command:**
```bash
python main.py -u "[YOUR URL]" -v
```

**Expected Behavior:**

1. Fetch and parse HTML successfully
2. Extract all metadata (title, category, date, likes, description)
3. Translate Korean text to English
4. Download all media files with progress tracking
5. Save post to database
6. Create organized folder structure

**Success Criteria:**

- [ ] Post data extracted without errors
- [ ] All media files downloaded (no failures)
- [ ] Database entry created with all fields
- [ ] Korean text properly translated
- [ ] Files saved with sanitized filenames
- [ ] No duplicate entries created

**Expected Data:**

| Field | Expected Value |
|-------|----------------|
| Post Title (KR) | [Fill after running] |
| Post Title (EN) | [Fill after running] |
| Category | [Fill after running] |
| Date | [Fill after running] |
| Likes | [Fill after running] |
| Media Count | [Fill after running] |
| Media Types | [Fill after running] |

**Actual Results:**

- **Status:** [ ] ✅ PASS | [ ] ❌ FAIL | [ ] ⚠️ PARTIAL
- **Date Tested:** ___________
- **Test Duration:** ___________
- **Files Downloaded:** ___________
- **Database Entry:** [ ] Created | [ ] Updated | [ ] Skipped

**Notes:**

---

### T-002: Board Page - Gallery View

**Test Name:** Board Page Gallery View Extraction

**Test Type:** Board Page

**Priority:** High

**Purpose:**
Test post link extraction from gallery-style board pages (ol.bd_lst structure)

**Prerequisites:**
- [ ] Virtual environment activated
- [ ] Database ready

**Test URL:**
```
[YOUR BOARD URL - Example: https://www.kgirls.net/ggor or https://www.kgirls.net/stars]
```

**Command:**
```bash
python main.py -u "[YOUR BOARD URL]" -p single -v
```

**Expected Behavior:**

1. Detect page type as BOARD
2. Extract all post links from current page
3. Extract thumbnails (320x480 resolution)
4. Parse pagination component
5. Download first N posts (based on page content)

**Success Criteria:**

- [ ] Page type detected correctly
- [ ] All visible posts extracted (typically 20-30 per page)
- [ ] Thumbnails extracted from gallery view
- [ ] Pagination info parsed correctly
- [ ] No duplicate post URLs
- [ ] All posts downloaded successfully

**Expected Data:**

| Field | Expected Value |
|-------|----------------|
| Page Type | BOARD |
| Posts Found | [Expected count] |
| Thumbnail Resolution | 320x480 |
| Current Page | [Page number] |
| Total Pages | [Total if available] |

**Actual Results:**

- **Status:** [ ] ✅ PASS | [ ] ❌ FAIL | [ ] ⚠️ PARTIAL
- **Date Tested:** ___________
- **Posts Extracted:** ___________
- **Posts Downloaded:** ___________
- **Failed Downloads:** ___________

**Notes:**

---

### T-003: List Page - List View

**Test Name:** List Page View Extraction

**Test Type:** List Page

**Priority:** High

**Purpose:**
Test post link extraction from list-style pages (ul.bd_lst structure) with small thumbnails

**Prerequisites:**
- [ ] Virtual environment activated
- [ ] Database ready

**Test URL:**
```
[YOUR LIST URL - Example: https://www.kgirls.net/mgall or https://www.kgirls.net/issue]
```

**Command:**
```bash
python main.py -u "[YOUR LIST URL]" -p single -v
```

**Expected Behavior:**

1. Detect page type as LIST
2. Extract all post links from current page
3. Extract thumbnails (100x100 resolution)
4. Attempt thumbnail upgrade to 300x300
5. Download posts with upgraded thumbnails

**Success Criteria:**

- [ ] Page type detected correctly
- [ ] All visible posts extracted
- [ ] Small thumbnails (100x100) detected
- [ ] Thumbnail upgrade attempted for each
- [ ] Upgraded thumbnails downloaded when available
- [ ] Fallback to original if upgrade fails

**Expected Data:**

| Field | Expected Value |
|-------|----------------|
| Page Type | LIST |
| Posts Found | [Expected count] |
| Original Thumbnail | 100x100 |
| Upgraded Thumbnail | 300x300 |
| Upgrade Success Rate | [Percentage] |

**Actual Results:**

- **Status:** [ ] ✅ PASS | [ ] ❌ FAIL | [ ] ⚠️ PARTIAL
- **Date Tested:** ___________
- **Thumbnail Upgrades Successful:** ___________
- **Thumbnail Upgrades Failed:** ___________

**Notes:**

---

### T-004: Pagination - Prompt Mode

**Test Name:** Interactive Pagination with User Prompts

**Test Type:** Board Page

**Priority:** High

**Purpose:**
Test pagination with interactive prompts after each page

**Prerequisites:**
- [ ] Virtual environment activated
- [ ] Ready to interact with prompts

**Test URL:**
```
[YOUR BOARD URL]
```

**Command:**
```bash
python main.py -u "[YOUR BOARD URL]" -i
# Or: python main.py -u "[YOUR BOARD URL]" -p prompt
```

**Expected Behavior:**

1. Download posts from first page
2. Display prompt: "Download next page? (y/n/all/range)"
3. Accept user input (test with 'y', then 'n')
4. Continue or stop based on input
5. Display statistics at end

**Success Criteria:**

- [ ] First page downloads successfully
- [ ] Prompt appears after first page
- [ ] 'y' downloads next page
- [ ] 'n' stops pagination
- [ ] 'all' continues automatically (if tested)
- [ ] Statistics display correctly

**Actual Results:**

- **Status:** [ ] ✅ PASS | [ ] ❌ FAIL | [ ] ⚠️ PARTIAL
- **Date Tested:** ___________
- **Pages Downloaded:** ___________
- **Prompt Behavior:** ___________

**Notes:**

---

### T-005: Pagination - All Pages

**Test Name:** Automatic All Pages Download

**Test Type:** Board Page

**Priority:** High

**Purpose:**
Test automatic pagination through all available pages

**Prerequisites:**
- [ ] Virtual environment activated
- [ ] CAUTION: This may download many posts
- [ ] Sufficient disk space
- [ ] Stable internet connection

**Test URL:**
```
[YOUR BOARD URL - Choose a board with few pages for testing]
```

**Command:**
```bash
python main.py -u "[YOUR BOARD URL]" -p all -v
```

**Expected Behavior:**

1. Download posts from page 1
2. Automatically detect and fetch page 2
3. Continue through all pages without prompts
4. Stop when no more pages available
5. Display final statistics

**Success Criteria:**

- [ ] All pages downloaded automatically
- [ ] No user interaction required
- [ ] Correct page count processed
- [ ] No duplicate posts in database
- [ ] Statistics show total across all pages

**Actual Results:**

- **Status:** [ ] ✅ PASS | [ ] ❌ FAIL | [ ] ⚠️ PARTIAL
- **Date Tested:** ___________
- **Total Pages:** ___________
- **Total Posts:** ___________
- **Duration:** ___________

**Notes:**

---

### T-006: Pagination - Range Mode

**Test Name:** Page Range Download

**Test Type:** Board Page

**Priority:** Medium

**Purpose:**
Test downloading specific page range

**Prerequisites:**
- [ ] Virtual environment activated
- [ ] Know valid page range for test URL

**Test URL:**
```
[YOUR BOARD URL]
```

**Command:**
```bash
python main.py -u "[YOUR BOARD URL]" -p range --start 1 --end 3 -v
```

**Expected Behavior:**

1. Download only pages 1, 2, and 3
2. Skip pages before start and after end
3. Display progress for each page
4. Stop after page 3

**Success Criteria:**

- [ ] Only specified pages downloaded (1-3)
- [ ] Pages outside range not accessed
- [ ] Correct post count for range
- [ ] Statistics match expected range

**Actual Results:**

- **Status:** [ ] ✅ PASS | [ ] ❌ FAIL | [ ] ⚠️ PARTIAL
- **Date Tested:** ___________
- **Pages Downloaded:** ___________
- **Posts Downloaded:** ___________

**Notes:**

---

### T-007: Search Results

**Test Name:** Search Results Page Extraction

**Test Type:** Search Page

**Priority:** Medium

**Purpose:**
Test extraction from search results with query parameters

**Prerequisites:**
- [ ] Virtual environment activated
- [ ] Valid search URL with results

**Test URL:**
```
[YOUR SEARCH URL - Example: https://www.kgirls.net/ggor?_filter=search&search_target=title_content&search_keyword=XXX]
```

**Command:**
```bash
python main.py -u "[YOUR SEARCH URL]" -p single -v
```

**Expected Behavior:**

1. Detect page type (may show as SEARCH or BOARD/LIST)
2. Preserve query parameters in pagination
3. Extract posts matching search query
4. Parse pagination with search params intact

**Success Criteria:**

- [ ] Search results extracted correctly
- [ ] Query parameters preserved
- [ ] Pagination URLs include search params
- [ ] Posts match search criteria

**Actual Results:**

- **Status:** [ ] ✅ PASS | [ ] ❌ FAIL | [ ] ⚠️ PARTIAL
- **Date Tested:** ___________
- **Posts Found:** ___________

**Notes:**

---

### T-008: Duplicate Detection

**Test Name:** Duplicate Post Prevention

**Test Type:** Edge Case

**Priority:** High

**Purpose:**
Verify duplicate detection prevents re-downloading existing posts

**Prerequisites:**
- [ ] Virtual environment activated
- [ ] Post already in database from previous test

**Test URL:**
```
[SAME URL FROM T-001 OR PREVIOUS TEST]
```

**Command:**
```bash
# First run (if needed)
python main.py -u "[YOUR URL]" -v

# Second run (should skip)
python main.py -u "[YOUR URL]" -v
```

**Expected Behavior:**

1. First run: Downloads post normally
2. Second run: Detects duplicate
3. Display message: "Post already exists in database"
4. Skip scraping and downloading
5. No duplicate database entries

**Success Criteria:**

- [ ] Duplicate detected on second run
- [ ] No files re-downloaded
- [ ] Clear skip message displayed
- [ ] Database has only one entry
- [ ] Statistics remain consistent

**Actual Results:**

- **Status:** [ ] ✅ PASS | [ ] ❌ FAIL | [ ] ⚠️ PARTIAL
- **Date Tested:** ___________
- **Duplicate Detection:** ___________

**Notes:**

---

### T-009: Force Re-download

**Test Name:** Force Re-download Existing Post

**Test Type:** Edge Case

**Priority:** Medium

**Purpose:**
Test --force-redownload flag overrides duplicate detection

**Prerequisites:**
- [ ] Virtual environment activated
- [ ] Post already in database

**Test URL:**
```
[EXISTING POST URL]
```

**Command:**
```bash
python main.py -u "[YOUR URL]" -f -v
```

**Expected Behavior:**

1. Ignore duplicate detection
2. Re-scrape post data
3. Re-download media files
4. Update database entry

**Success Criteria:**

- [ ] Post re-scraped despite existing entry
- [ ] Files re-downloaded (or skipped if identical)
- [ ] Database entry updated with new timestamp
- [ ] No errors or conflicts

**Actual Results:**

- **Status:** [ ] ✅ PASS | [ ] ❌ FAIL | [ ] ⚠️ PARTIAL
- **Date Tested:** ___________

**Notes:**

---

### T-010: Invalid URL Handling

**Test Name:** Error Handling for Invalid Post URL

**Test Type:** Error Handling

**Priority:** High

**Purpose:**
Verify graceful error handling for non-existent posts

**Prerequisites:**
- [ ] Virtual environment activated

**Test URL:**
```
https://www.kgirls.net/ggor/999999999
```

**Command:**
```bash
python main.py -u "https://www.kgirls.net/ggor/999999999" -v
```

**Expected Behavior:**

1. Attempt to fetch URL
2. Receive 404 or error response
3. Display clear error message
4. Exit gracefully without crash
5. No corrupted database entries

**Success Criteria:**

- [ ] Error detected and handled
- [ ] Clear error message displayed
- [ ] No application crash
- [ ] Database remains intact
- [ ] No partial downloads left

**Actual Results:**

- **Status:** [ ] ✅ PASS | [ ] ❌ FAIL | [ ] ⚠️ PARTIAL
- **Date Tested:** ___________
- **Error Message:** ___________

**Notes:**

---

### T-011: Network Interruption

**Test Name:** Retry Logic on Network Failure

**Test Type:** Error Handling

**Priority:** Medium

**Purpose:**
Test retry mechanism handles temporary network issues

**Prerequisites:**
- [ ] Virtual environment activated
- [ ] Ability to simulate network interruption (optional)

**Test URL:**
```
[YOUR URL]
```

**Command:**
```bash
python main.py -u "[YOUR URL]" -v
# Optionally disconnect network during download
```

**Expected Behavior:**

1. Begin downloading media files
2. Encounter network error (simulated or real)
3. Retry download with exponential backoff
4. Continue after successful retry
5. Log retry attempts

**Success Criteria:**

- [ ] Retry logic activated on failure
- [ ] Exponential backoff working
- [ ] Download resumes after retry
- [ ] Maximum retry attempts respected (3)
- [ ] Failed downloads logged

**Actual Results:**

- **Status:** [ ] ✅ PASS | [ ] ❌ FAIL | [ ] ⚠️ PARTIAL
- **Date Tested:** ___________
- **Retry Attempts:** ___________

**Notes:**

---

### T-012: Database Statistics

**Test Name:** Database Statistics Accuracy

**Test Type:** Edge Case

**Priority:** Medium

**Purpose:**
Verify database statistics calculation is accurate

**Prerequisites:**
- [ ] Virtual environment activated
- [ ] Database with known number of posts

**Test URL:**
```
N/A - Use existing database
```

**Command:**
```bash
python main.py --list-stats
```

**Expected Behavior:**

1. Calculate total posts
2. Calculate total media files
3. Calculate total likes
4. Display formatted statistics

**Success Criteria:**

- [ ] Post count matches actual entries
- [ ] Media count matches sum of all post media
- [ ] Likes count matches sum of all post likes
- [ ] Statistics display formatted correctly

**Expected Data:**

| Metric | Expected Value | Actual Value |
|--------|----------------|--------------|
| Total Posts | [Count] | _____ |
| Total Media Files | [Count] | _____ |
| Total Likes | [Count] | _____ |

**Actual Results:**

- **Status:** [ ] ✅ PASS | [ ] ❌ FAIL | [ ] ⚠️ PARTIAL
- **Date Tested:** ___________

**Notes:**

---

### T-013: Translation Accuracy

**Test Name:** Korean to English Translation

**Test Type:** Single Post

**Priority:** Medium

**Purpose:**
Verify translation quality for titles, categories, and descriptions

**Prerequisites:**
- [ ] Virtual environment activated
- [ ] deep-translator installed

**Test URL:**
```
[YOUR URL WITH KOREAN TEXT]
```

**Command:**
```bash
python main.py -u "[YOUR URL]" -v
```

**Expected Behavior:**

1. Extract Korean text from title, category, description
2. Translate each field to English
3. Store both original and translated versions
4. Display translated text in output

**Success Criteria:**

- [ ] All Korean text fields translated
- [ ] Translations are coherent (not gibberish)
- [ ] Original Korean preserved in database
- [ ] Translations stored in database
- [ ] No translation errors

**Expected Data:**

| Field | Korean Text | English Translation |
|-------|-------------|---------------------|
| Title | [Fill] | [Fill] |
| Category | [Fill] | [Fill] |
| Description | [Fill] | [Fill] |

**Actual Results:**

- **Status:** [ ] ✅ PASS | [ ] ❌ FAIL | [ ] ⚠️ PARTIAL
- **Date Tested:** ___________
- **Translation Quality:** ___________

**Notes:**

---

### T-014: Thumbnail Download

**Test Name:** Thumbnail Download and Storage

**Test Type:** Single Post

**Priority:** Low

**Purpose:**
Verify thumbnail extraction and download from post listings

**Prerequisites:**
- [ ] Virtual environment activated
- [ ] Test with board or list page

**Test URL:**
```
[BOARD OR LIST PAGE URL]
```

**Command:**
```bash
python main.py -u "[YOUR URL]" -p single -v
```

**Expected Behavior:**

1. Extract thumbnail URLs from post listings
2. Upgrade resolution if possible (100x100 → 300x300)
3. Download thumbnails for each post
4. Save as thumbnail.jpg in post directory
5. Store thumbnail URL in database

**Success Criteria:**

- [ ] Thumbnails extracted from listings
- [ ] Resolution upgrade attempted
- [ ] Thumbnails downloaded successfully
- [ ] Thumbnail files exist in post folders
- [ ] thumbnail_url field populated in database

**Actual Results:**

- **Status:** [ ] ✅ PASS | [ ] ❌ FAIL | [ ] ⚠️ PARTIAL
- **Date Tested:** ___________
- **Thumbnails Downloaded:** ___________

**Notes:**

---

### T-015: Skip Thumbnails Flag

**Test Name:** Skip Thumbnail Downloads

**Test Type:** Edge Case

**Priority:** Low

**Purpose:**
Test --no-thumbnails flag skips thumbnail downloads

**Prerequisites:**
- [ ] Virtual environment activated

**Test URL:**
```
[BOARD PAGE URL]
```

**Command:**
```bash
python main.py -u "[YOUR URL]" -p single --no-thumbnails -v
```

**Expected Behavior:**

1. Extract posts from page
2. Download post content (media files)
3. Skip thumbnail downloads completely
4. Complete successfully without thumbnails

**Success Criteria:**

- [ ] Posts downloaded successfully
- [ ] No thumbnail.jpg files created
- [ ] thumbnail_url field may be empty or null
- [ ] No thumbnail download attempts logged

**Actual Results:**

- **Status:** [ ] ✅ PASS | [ ] ❌ FAIL | [ ] ⚠️ PARTIAL
- **Date Tested:** ___________

**Notes:**

---

## Test Execution Checklist

### Pre-Testing
- [ ] Virtual environment activated: `source venv/bin/activate`
- [ ] Dependencies installed: `pip install -r requirements.txt`
- [ ] Database backed up (if needed): `cp data/database.json data/database.backup.json`
- [ ] Sufficient disk space: `df -h`
- [ ] Internet connection stable

### During Testing
- [ ] Document actual results for each test
- [ ] Screenshot errors (if applicable)
- [ ] Save terminal output to log files
- [ ] Note any unexpected behavior
- [ ] Check database after each test

### Post-Testing
- [ ] Review all PASS/FAIL statuses
- [ ] Identify patterns in failures
- [ ] Update bug tracking (if applicable)
- [ ] Clean up test data (optional)
- [ ] Restore database backup (if needed)

---

## Bug Report Template

If you encounter issues during testing, use this format to report:

**Bug ID:** [B-XXX]

**Test Case:** [T-XXX where bug was found]

**Severity:** [Critical | High | Medium | Low]

**Summary:** [One-line description]

**Description:**
[Detailed description of the bug]

**Steps to Reproduce:**
1. [Step 1]
2. [Step 2]
3. [Step 3]

**Expected Behavior:**
[What should happen]

**Actual Behavior:**
[What actually happened]

**Error Message:**
```
[Paste error message/stack trace]
```

**Environment:**
- Python Version: [e.g., 3.14]
- OS: [e.g., Linux, Windows, macOS]
- Dependencies: [any relevant package versions]

**Workaround:**
[Temporary solution, if any]

---

## Test Summary Report Template

**Test Session Date:** [YYYY-MM-DD]

**Tester:** [Your name]

**Total Tests:** [Number]

**Results:**
- ✅ Passed: [Number]
- ❌ Failed: [Number]
- ⚠️ Partial: [Number]
- ⏭️ Skipped: [Number]

**Critical Issues Found:** [Number]

**Recommendations:**
1. [Recommendation 1]
2. [Recommendation 2]

**Next Steps:**
- [ ] [Action item 1]
- [ ] [Action item 2]
