# Development Roadmap: kgirls Scraper

This document matches the implementation plan to a logical coding sequence. We will follow a **"Bottom-Up" approach**, ensuring we can scrape a single post successfully before building the crawler loop or database.

## Phase 1: Environment & Project Setup ✅

**Status:** ✅ Completed

**Goal:** Establish the file structure and install necessary libraries.

1.  **Create Directory Structure:**
    - Initialize the folders as defined in `Estructure.md` (`modules/`, `utils/`, `data/`).
    - Create empty `__init__.py` files to make them Python packages.

2.  **Virtual Environment:**
    - Create and activate a Python virtual environment (`venv`).

3.  **Dependencies:**
    - Create `requirements.txt`.
    - Install core libraries:
      - `requests` (HTTP calls)
      - `beautifulsoup4` (HTML parsing)
      - `deep-translator` (Translation - updated from googletrans for Python 3.14 compatibility)

**Completed:** Directory structure created, venv initialized, all dependencies installed successfully.

---

## Phase 2: Configuration (`config.py`) ✅

**Status:** ✅ Completed

**Goal:** Centralize settings to avoid hardcoding and blocking.

1.  **Define Constants:**
    - `BASE_URL`: "https://www.kgirls.net"
    - `DOWNLOAD_PATH`: Absolute path to the `data/` folder.
    - `TIMEOUT`: Connection timeout (e.g., 10 seconds).

2.  **Anti-Blocking Headers:**
    - Set a realistic `User-Agent` dictionary to mimic a standard browser (Chrome/Firefox).

**Completed:** Configuration file created with BASE_URL, DOWNLOAD_DIR, HEADERS, TIMEOUT, and DATABASE_FILE constants.

---

## Phase 3: The Scraper Prototype (`modules/scraper.py`) ✅

**Status:** ✅ Completed

**Goal:** Extract data from a _single_ known URL.

1.  **Fetch Logic:**
    - Implement a method using `requests` to get the page HTML.
    - Handle basic errors (404, timeouts).

2.  **Parse Logic (The hardest part):**
    - Use `BeautifulSoup` to target specific CSS selectors.
    - **Target Data:**
      - Post Title (Korean).
      - Date.
      - Media URLs (images/videos inside the content container).
    - _Note:_ We will probably need to inspect the live site using Browser DevTools (F12) to find the right classes (e.g., `.post-content`, `.title`).

3.  **Unit Test:**
    - Add a `if __name__ == "__main__":` block at the bottom of the file to test scraping one specific URL and printing the result.

---

### HTML Structure Analysis

**Status:** ✅ Completed

After inspecting the post pages, the following CSS selectors and patterns were identified:

#### Main Container

Each post is contained within a `<div id="content">` element.

#### 1. Post Metadata (`.top_area.ngeb`)

All metadata is contained within `<div class="top_area ngeb">`:

- **Title**: Inside an `h1` tag with class `np_18px`:
  - The title text is within an `<a>` tag inside this `h1`.
  - Example:

  ```html
  <div class="top_area ngeb" style=";">
    <strong class="cate fl" title="Category">레드벨벳</strong>
    <div class="fr">
      <span class="date m_no">2025.05.28 07:36</span>
    </div>
    <h1 class="np_18px">
      <a href="https://www.kgirls.net/stars/729464"
        >레드벨벳 아이린 스춤 너무 짧은 원피스</a
      >
    </h1>
  </div>
  ```

- **Category**: Inside a `<strong>` tag with class `cate fl` (optional field):

  ```html
  <strong class="cate fl" title="Category">레드벨벳</strong>
  ```

  - **Note**: Some posts may not have a category.

- **Date**: Inside a `<span>` with class `date m_no`:

  ```html
  <span class="date m_no">2025.05.28 07:36</span>
  ```

  - Format: `YYYY.MM.DD HH:MM`

- **Post URL**: Can be extracted from the `href` attribute of the `<a>` tag inside `h1`, or passed as input parameter.

#### 2. Media Content (`.main_content`)

All media files are within `<div class="main_content">`:

- **Videos**: `<video>` tags with `src` attribute pointing to `.mp4` files
- **Images**: `<img>` tags with `src` attribute

**Example structure:**

```html
<div class="main_content">
  <!--BeforeDocument(729464,319782)-->
  <div
    class="document_729464_319782 rhymix_content xe_content"
    data-pswp-uid="1"
  >
    <p style="text-align: center;">
      <video
        autoplay=""
        controls=""
        data-file-srl="729466"
        loop=""
        muted=""
        playsinline=""
        poster="/files/attach/images/214/464/729/59f5f6c6114e2123b23edb5e6320f763.jpg"
        src="https://media.kgirls.net/files/mp4/505/irene-redvelvet-chm-1.2-www.kgirls.net.mp4"
      >
        &nbsp;
      </video>
    </p>

    <p style="text-align: center;">&nbsp;</p>

    <p style="text-align: center;">
      <video
        autoplay=""
        controls=""
        data-file-srl="729467"
        loop=""
        muted=""
        playsinline=""
        poster="/files/attach/images/214/464/729/bed743ff5ce236e3bf0fedaaafaf8a8c.jpg"
        src="https://media.kgirls.net/files/mp4/505/irene-redvelvet-chm-2-www.kgirls.net.mp4"
      >
        &nbsp;
      </video>
    </p>

    <p style="text-align: center;">&nbsp;</p>

    <p style="text-align: center;">
      <video
        autoplay=""
        controls=""
        data-file-srl="729468"
        loop=""
        muted=""
        playsinline=""
        poster="/files/attach/images/214/464/729/cf0594fe88960d3f1ebdadded1973788.jpg"
        src="https://media.kgirls.net/files/mp4/505/irene-redvelvet-chm-3-www.kgirls.net.mp4"
      >
        &nbsp;
      </video>
    </p>

    <p style="text-align: center;">&nbsp;</p>

    <p style="text-align: center;">
      <video
        autoplay=""
        controls=""
        data-file-srl="729469"
        loop=""
        muted=""
        playsinline=""
        poster="/files/attach/images/214/464/729/6e27262750b48e5a06fa9a0eca509bf9.jpg"
        src="https://media.kgirls.net/files/mp4/505/irene-redvelvet-chm-4-www.kgirls.net.mp4"
      >
        &nbsp;
      </video>
    </p>

    <p style="text-align: center;">&nbsp;</p>

    <p style="text-align: center;">
      <video
        autoplay=""
        controls=""
        data-file-srl="729470"
        loop=""
        muted=""
        playsinline=""
        poster="/files/attach/images/214/464/729/605a42fb5a7d92b082f53301f1d2717d.jpg"
        src="https://media.kgirls.net/files/mp4/505/irene-redvelvet-chm-5-www.kgirls.net.mp4"
      >
        &nbsp;
      </video>
    </p>

    <p style="text-align: center;">&nbsp;</p>

    <p style="text-align: center;">
      <video
        autoplay=""
        controls=""
        data-file-srl="729471"
        loop=""
        muted=""
        playsinline=""
        poster="/files/attach/images/214/464/729/704112f68c9d531852a32070a2e14ac7.jpg"
        src="https://media.kgirls.net/files/mp4/505/irene-redvelvet-chm-6-www.kgirls.net.mp4"
      >
        &nbsp;
      </video>
    </p>

    <p style="text-align: center;">&nbsp;</p>

    <p style="text-align: center;">
      <video
        autoplay=""
        controls=""
        data-file-srl="729472"
        loop=""
        muted=""
        playsinline=""
        poster="/files/attach/images/214/464/729/15b34cbf7560dde08cb4881f3a58412a.jpg"
        src="https://media.kgirls.net/files/mp4/505/irene-redvelvet-chm-7-www.kgirls.net.mp4"
      >
        &nbsp;
      </video>
    </p>

    <p style="text-align: center;">&nbsp;</p>

    <p style="text-align: center;">
      <video
        autoplay=""
        controls=""
        data-file-srl="729473"
        loop=""
        muted=""
        playsinline=""
        poster="/files/attach/images/214/464/729/60d358833b0867e5a2839070d6ce93a0.jpg"
        src="https://media.kgirls.net/files/mp4/505/irene-redvelvet-chm-8-www.kgirls.net.mp4"
      >
        &nbsp;
      </video>
    </p>

    <p style="text-align: center;">&nbsp;</p>

    <p style="text-align: center;">
      <video
        autoplay=""
        controls=""
        data-file-srl="729474"
        loop=""
        muted=""
        playsinline=""
        poster="/files/attach/images/214/464/729/a9e8c851d682099ba10af7b88c55c2f9.jpg"
        src="https://media.kgirls.net/files/mp4/505/irene-redvelvet-chm-9-www.kgirls.net.mp4"
      >
        &nbsp;
      </video>
    </p>

    <p style="text-align: center;">&nbsp;</p>

    <p style="text-align: center;">
      <video
        autoplay=""
        controls=""
        data-file-srl="729475"
        loop=""
        muted=""
        playsinline=""
        poster="/files/attach/images/214/464/729/6eb40facb14c0b76ee7082d8645784f8.jpg"
        src="https://media.kgirls.net/files/mp4/505/irene-redvelvet-chm-10-www.kgirls.net.mp4"
      >
        &nbsp;
      </video>
    </p>

    <p style="text-align: center;">&nbsp;</p>

    <p style="text-align: center;">
      <video
        autoplay=""
        controls=""
        data-file-srl="729476"
        loop=""
        muted=""
        playsinline=""
        poster="/files/attach/images/214/464/729/6b81116f85b743777a4b9f60e2efde62.jpg"
        src="https://media.kgirls.net/files/mp4/505/irene-redvelvet-chm-11-www.kgirls.net.mp4"
      >
        &nbsp;
      </video>
    </p>

    <p style="text-align: center;">&nbsp;</p>

    <p style="text-align: center;">
      <a href="https://www.kgirls.net/stars/729464"
        ><img
          src="/files/attach/images/214/464/729/e469b9d1f3567f03f7d4e229f582493c.jpg"
          alt="www.kgirls.net.jpg"
          style=""
      /></a>
    </p>

    <p style="text-align: center;">&nbsp;</p>

    <p style="text-align: center;">레드벨벳 아이린 스튜디오춤 TILT 공연</p>

    <p style="text-align: center;">&nbsp;</p>
  </div>
  <!--AfterDocument(729464,319782)-->
  <div class="vote_sb5">
    <a class="" href="#" onclick="vote_doVote('Up','729464');return false;">
      <b>🍑<span id="vm_v_count">204</span></b>
      <p>좋아요</p>
    </a>
    <a class="scrap" href="#" onclick="scrapDocument(729464); return false;">
      <b>🤍</b>
      <p>스크랩</p>
    </a>

    <script>
      function scrapDocument(document_srl) {
        jQuery.exec_json(
          "member.procMemberScrapDocument",
          { target_srl: document_srl },
          function (data) {
            if (data.error === 0) {
              alert("등록했습니다.");
            } else {
              alert(data.message);
            }
          },
        );
      }
    </script>
  </div>
</div>
```

**Extraction Strategy:**

- Extract all `src` attributes from `<video>` and `<img>` tags within the `.main_content` container.
- Handle both absolute URLs (starting with `https://`) and relative URLs (starting with `/`).

#### 3. Like Count (`.vote_sb5`)

Located within `<div class="vote_sb5">` after the main content:

```html
<b>🍑<span id="vm_v_count">204</span></b>
```

**Note**: Dislike count is not available on this platform.

#### 4. Post Description

Text content can be extracted from `<p>` tags within `.main_content`:

- **Separator paragraphs** (should be ignored):

  ```html
  <p style="text-align: center;">&nbsp;</p>
  ```

- **Actual description** (should be extracted):
  ```html
  <p style="text-align: center;">레드벨벳 아이린 스튜디오춤 TILT 공연</p>
  ```

**Extraction Logic:**

- Select all `<p>` tags within `.main_content` that:
  - Do not contain `<video>` or `<img>` tags
  - Do not contain only `&nbsp;` or whitespace
  - Concatenate text from multiple qualifying paragraphs

**Completed:** Full parsing implementation successfully extracts title, category, date, likes, 13 media files (12 videos + 1 image), and description. UTF-8 encoding properly handled for Korean text.

---

## Phase 4: Utilities Implementation ✅

**Status:** ✅ Completed

**Goal:** Support the scraper with file naming and translation.

1.  **Filename Sanitization:**
    - Create `utils/text_utils.py`.
    - Function to strip illegal characters (like `/`, `:`, `*`) from titles so they can be valid folder names.

2.  **Translation:**
    - Add a function to translate Korean text to English using `deep-translator`.
    - Translate title, category, and description fields.

**Completed:**

- `sanitize_filename()` removes illegal characters and formats names for safe file system usage
- `translate_text()` successfully translates Korean to English using GoogleTranslator
- `translate_post_data()` automatically translates all text fields in post data
- File system structure visualization implemented to preview download organization

---

## Phase 5: The Downloader (`modules/downloader.py`) ✅

**Status:** ✅ Complete

**Goal:** Save the findings to the disk.

1.  **Download Logic:**
    - Function taking a URL and a destination path.
    - Stream the request to handle large video files efficiently.
    - Error handling for failed downloads.
    - Error handling for network issues, retries, and logging.
    - Resume interrupted downloads where feasible.

**Completion Summary:**

- ✅ Created `modules/downloader.py` with `MediaDownloader` class
- ✅ Implemented streaming downloads with configurable chunk size (8192 bytes)
- ✅ Added retry logic with exponential backoff (max 3 attempts)
- ✅ Progress tracking for large files showing download speed
- ✅ Skip existing files to avoid re-downloading
- ✅ Batch download support with success/failed/skipped tracking
- ✅ Created `utils/database_manager.py` with `DatabaseManager` class
- ✅ JSON persistence for tracking downloaded posts
- ✅ Duplicate detection to prevent re-scraping
- ✅ Database statistics and backup for corrupted files
- ✅ Integration test successful: downloaded 13 media files (12 videos + 1 image, 56MB total)
- ✅ Database properly tracks all metadata: titles (KR/EN), category, date, likes, descriptions (KR/EN), media URLs with local paths

---

## Phase 6: The Link Discovery Logic (`modules/crawler.py`) ⏳

**Status:** ⏳ Pending

**Goal:** Find _new_ posts to scrape from various page types.

### 6.1 Page Types Analysis

The site contains three types of pages with post listings:

#### A. Board Pages (Gallery View)
- **URL Pattern:** `https://www.kgirls.net/stars`, `https://www.kgirls.net/ggor`, `https://www.kgirls.net/kgif`
- **Display:** Grid/gallery layout with thumbnails

#### B. List Pages (List View)
- **URL Pattern:** `https://www.kgirls.net/mgall`, `https://www.kgirls.net/issue`
- **Display:** Vertical list layout
- **Note:** Similar to boards but with different formatting

#### C. Search Results
- **URL Pattern:** `https://www.kgirls.net/ggor?_filter=search&search_target=title_content&search_keyword=%EB%AF%B8%EB%82%98`
- **Pagination:** Second page example: `...&page=2&division=-884953`
- **Note:** First page has no `page=1` parameter; pagination starts from page 2
- **Variable Structure:** URL structure varies based on search query parameters

### 6.2 Pagination Logic

**Requirements:**

1. **Universal Starting Point:**
   - Accept any of the three page types as input
   - Auto-detect page type and structure

2. **Pagination Detection:**
   - All page types use the same pagination component (`.bd_pg.clear`)
   - Extract available page numbers and next page links

3. **User Control:**
   - Interactive prompt: "Download next page? (y/n/all/range)"
   - Command-line parameter to skip prompt:
     - `--page-mode=single` - Download only specified page
     - `--page-mode=first` - Download only first page
     - `--page-mode=all` - Download all pages automatically
     - `--page-mode=range --start=1 --end=5` - Download page range

#### Pagination Component Structure

**HTML Container:** `<form class="bd_pg clear">` > `<fieldset>`

**Key Elements:**
- Current page: `<a class="frst_last bubble this">` or `<strong class="direction">`
- Page links: `<a href="/board?page=N">N</a>`
- Next page: `<a class="direction">` with `fa-angle-right` icon
- Varies by total posts and current position

**Example: Board Page Pagination**

```html
<form action="/" method="get" class="bd_pg clear">
  <fieldset>
    <legend class="blind">Board Pagination</legend>
    <input type="hidden" name="mid" value="ggor">
    <input type="hidden" name="listStyle" value="gallery">
    
    <strong class="direction"><i class="fa fa-solid fa-angle-left"></i></strong>
    <a class="frst_last bubble this" href="/ggor" title="첫 페이지">1</a>
    <a href="/ggor?page=2">2</a>
    <a href="/ggor?page=3">3</a>
    <!-- ... more page numbers ... -->
    <a href="/ggor?page=2" class="direction"><i class="fa fa-solid fa-angle-right"></i></a>
  </fieldset>
</form>
```

**Example: Search Results Pagination**

```html
<form action="/" method="get" class="bd_pg clear">
  <fieldset>
    <legend class="blind">Board Pagination</legend>
    <input type="hidden" name="mid" value="mgall">
    <input type="hidden" name="search_keyword" value="지효">
    <input type="hidden" name="search_target" value="title_content">
    
    <strong class="direction"><i class="fa fa-solid fa-angle-left"></i></strong>
    <a class="frst_last bubble this" href="/mgall?_filter=search&search_target=title_content&search_keyword=%EC%A7%80%ED%9A%A8&division=-1203906" title="첫 페이지">1</a>
    <a href="/mgall?_filter=search&search_target=title_content&search_keyword=%EC%A7%80%ED%9A%A8&page=2&division=-1203906">2</a>
    <!-- ... more page numbers ... -->
    <a href="/mgall?_filter=search&...&page=2" class="direction"><i class="fa fa-solid fa-angle-right"></i></a>
  </fieldset>
</form>
```

### 6.3 Post Extraction

**Goal:** Extract all post links from board/list pages

#### A. Board Pages (Gallery View)

**Reference:** [Board Page Example](BoardExample.md#board-example)

**HTML Structure:**
```
<div id="content">
  └── <div class="bd_lst_wrp">
      └── <ol class="bd_lst bd_tmb_lst gall_style img_load tmb_bg clear">
          └── <li> (each post)
              └── <a class="hx fixed" href="/board/post_id">
```

**Post Link Selector:** `ol.bd_lst.bd_tmb_lst a.hx.fixed`

**Example HTML:**

```html
<li>
  <div class="tmb_wrp ribbon_v fin_load">
    <i class="bg fixed"></i><i class="bg2 fixed"></i>
    
    <img class="tmb"
         src="/files/thumbnails/666/639/320x480.fill.jpg?t=1740061211"
         alt="트와이스 나연 코르셋 의상으로 레전드 공연" />
    
    <a class="hx fixed" href="/ggor/639666">
      <span class="info_wrp">
        <span class="info st">
          <span class="padding">
            <b class="tl">2025/02/20</b> by <b>나연</b><br />
            <div class="gall_vocmt">
              <ul class="gall_vocmt_co">
                <span class="gall_vote">
                  <i class="fa-solid fa-heart"></i> <b>357</b>
                </span>
                <span class="gall_cmt">
                  <i class="fa-solid fa-comment fa-flip-horizontal"></i>
                  <b>73</b>
                </span>
              </ul>
            </div>
          </span>
        </span>
      </span>
    </a>
  </div>
  
  <p>
    <b>트와이스 나연 코르셋 의상으로 레전드 공연</b>
    <a class="replyNum" href="/ggor/639666#comment">73</a>
  </p>
</li>
```

**Extractable Data from Board Listing:**
- Post URL: `a.hx.fixed[href]`
- Thumbnail: `img.tmb[src]` (320x480 resolution)
- Date: `b.tl` text content
- Likes: `span.gall_vote > b` text content
- Comments: `span.gall_cmt > b` text content
- Title: `p > b` text content

**Important Note:** Thumbnails are preview images only. Full media content requires visiting individual post pages.

#### B. List Pages (List View)

**Reference:** [List Page Example](PageListExample.md#Page-with-list-of-posts-Example)

**HTML Structure:**
```
<div id="content">
  └── <div class="bd_lst_wrp">
      └── <ul class="bd_lst bd_zine zine zine1 bd_m_lst img_load">
          └── <li class="clear"> (each post)
              └── <a class="hx" href="/board/post_id">
```

**Post Link Selector:** `ul.bd_lst.bd_zine a.hx`

**Example HTML:**

```html
<li class="clear">
  <a class="hx" href="/mgall/1203852">
    <span class="blind">프로미스나인 이채영 윗슴</span>
  </a>
  
  <div class="rt_area is_tmb">
    <a href="/mgall/1203852" class="sklist_title">
      프로미스나인 이채영 윗슴
      <span class="tmb_new">
        <i class="mrk new">NEW</i>
      </span>
    </a>
    <div class="tmb_wrp fin_load">
      <img class="tmb"
           src="/files/thumbnails/852/203/001/100x100.fill.jpg?t=1769373665"
           alt="프로미스나인 이채영 윗슴" />
      <span class="tmb_format"><i class="fa-solid fa-play"></i></span>
    </div>
    <div class="info">
      <span class="member_0">ㅇㅇ</span>
      <span><b>4시간 전</b></span>
      <span><i class="fa-regular fa-comment-dots"></i><span>댓글</span><b> 0</b></span>
      <span><i class="fa-regular fa-eye"></i><span>조회수</span><b> 3936</b></span>
      <span class="info_vote"><i class="fa-regular fa-heart"></i><span> 18</span></span>
    </div>
  </div>
</li>
```

**Extractable Data from List Page:**
- Post URL: `a.hx[href]`
- Thumbnail: `img.tmb[src]` (100x100 resolution)
- Title: `a.sklist_title` text content
- Media type indicator: `span.tmb_format > i` (play icon = video)
- Author: `span.member_0` text content
- Time posted: `div.info > span > b` (first occurrence)
- Comments: Extract from icon `fa-comment-dots` parent
- Views: Extract from icon `fa-eye` parent
- Likes: `span.info_vote > span` text content

**Important Note:** Thumbnails are preview images only. Full media content requires visiting individual post pages.

### 6.4 Thumbnail Handling Strategy

#### Resolution Management

**Available Resolutions:**
- Board pages: `320x480.fill.jpg` (standard)
- List pages: `100x100.fill.jpg` (small)
- Potential upgrades: `300x300.fill.jpg`, `500x500.fill.jpg`

**Server Infrastructure:** Nginx-based thumbnail server

**Implementation Strategy:**

1. **Extract Original Thumbnail URL:**
   - Parse from `img.tmb[src]` attribute
   - Store original resolution in database

2. **Attempt Resolution Upgrade:**
   - For `100x100.fill.jpg` thumbnails, try `300x300.fill.jpg`
   - Make HEAD request to check availability
   - If 404: Fallback to original resolution
   - If 200: Use upgraded resolution

3. **Download & Store:**
   - Save as `thumbnail.jpg` in post directory
   - Record thumbnail URL in database

4. **Error Handling:**
   - Graceful fallback on failed upgrades
   - Log upgrade attempts for optimization
   - Skip thumbnail if completely unavailable

**Future Enhancement:** Generate custom thumbnails from downloaded media files for consistent quality and resolution control.

---

## Phase 7: Integration (`main.py`) ⏳

**Status:** ⏳ Pending

**Goal:** Tie everything together.

1.  **Orchestration Loop:**
    - Crawl Page -> Get Links -> Loop Links -> Scrape Post -> Download Media -> Save JSON.
