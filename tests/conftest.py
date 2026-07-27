"""
Pytest configuration and shared fixtures for kgirls scraper tests.
"""

import pytest
import os
import sys
import json
import tempfile
import shutil
from pathlib import Path
from unittest.mock import Mock, patch, MagicMock

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from modules.scraper import PostScraper
from modules.crawler import PageCrawler, PageType
from modules.downloader import MediaDownloader
from utils.database_manager import DatabaseManager
from utils.text_utils import sanitize_filename, translate_text


# ============================================================
# PATH FIXTURES
# ============================================================

@pytest.fixture
def fixtures_dir():
    """Return the path to the test fixtures directory."""
    return Path(__file__).parent / "fixtures"


@pytest.fixture
def temp_download_dir():
    """Create a temporary directory for downloads during tests."""
    temp_dir = tempfile.mkdtemp(prefix="kgirls_test_")
    yield temp_dir
    # Cleanup after test
    if os.path.exists(temp_dir):
        shutil.rmtree(temp_dir)


@pytest.fixture
def temp_db_path(temp_download_dir):
    """Create a temporary database file path."""
    return os.path.join(temp_download_dir, "test_database.json")


# ============================================================
# HTML FIXTURE LOADERS
# ============================================================

@pytest.fixture
def single_post_html(fixtures_dir):
    """Load the single post HTML fixture."""
    fixture_path = fixtures_dir / "single_post.html"
    if fixture_path.exists():
        return fixture_path.read_text(encoding='utf-8')
    # Return minimal HTML for tests if fixture doesn't exist
    return SAMPLE_SINGLE_POST_HTML


@pytest.fixture
def board_page_html(fixtures_dir):
    """Load the board page HTML fixture."""
    fixture_path = fixtures_dir / "board_page.html"
    if fixture_path.exists():
        return fixture_path.read_text(encoding='utf-8')
    return SAMPLE_BOARD_PAGE_HTML


@pytest.fixture
def list_page_html(fixtures_dir):
    """Load the list page HTML fixture."""
    fixture_path = fixtures_dir / "list_page.html"
    if fixture_path.exists():
        return fixture_path.read_text(encoding='utf-8')
    return SAMPLE_LIST_PAGE_HTML


@pytest.fixture
def search_page_html(fixtures_dir):
    """Load the search results HTML fixture."""
    fixture_path = fixtures_dir / "search_page.html"
    if fixture_path.exists():
        return fixture_path.read_text(encoding='utf-8')
    return SAMPLE_SEARCH_PAGE_HTML


@pytest.fixture
def empty_page_html():
    """Return HTML with no posts."""
    return """
    <html>
    <body>
        <div id="content">
            <div class="bd_lst_wrp">
                <ol class="bd_lst"></ol>
            </div>
        </div>
    </body>
    </html>
    """


@pytest.fixture
def error_page_html():
    """Return a 404-like error page."""
    return """
    <html>
    <body>
        <h1>404 Not Found</h1>
        <p>The requested page could not be found.</p>
    </body>
    </html>
    """


# ============================================================
# COMPONENT FIXTURES
# ============================================================

@pytest.fixture
def scraper():
    """Create a PostScraper instance."""
    return PostScraper()


@pytest.fixture
def crawler():
    """Create a PageCrawler instance."""
    return PageCrawler()


@pytest.fixture
def downloader():
    """Create a MediaDownloader instance."""
    return MediaDownloader(max_retries=1, chunk_size=1024)


@pytest.fixture
def database(temp_db_path):
    """Create a DatabaseManager with temporary database."""
    return DatabaseManager(db_path=temp_db_path)


# ============================================================
# MOCK FIXTURES
# ============================================================

@pytest.fixture
def mock_response():
    """Create a mock HTTP response factory."""
    def _create_response(text="", status_code=200, headers=None):
        response = Mock()
        response.text = text
        response.status_code = status_code
        response.headers = headers or {"Content-Type": "text/html; charset=UTF-8"}
        response.encoding = 'utf-8'
        response.raise_for_status = Mock()
        if status_code >= 400:
            response.raise_for_status.side_effect = Exception(f"HTTP {status_code}")
        return response
    return _create_response


@pytest.fixture
def mock_session(mock_response):
    """Create a mock requests.Session."""
    session = Mock()
    session.headers = {}
    session.get = Mock(return_value=mock_response(""))
    return session


@pytest.fixture
def mock_translator():
    """Mock the translation function."""
    def _translate(text):
        # Simple mock translations
        translations = {
            "아이브 가을": "Ive Fall",
            "블랙핑크 로제": "Blackpink Rosé",
            "권은비": "Kwon Eunbi",
        }
        for korean, english in translations.items():
            if korean in text:
                return text.replace(korean, english)
        return f"[Translated] {text}"
    return _translate


# ============================================================
# SAMPLE DATA FIXTURES
# ============================================================

@pytest.fixture
def sample_post_data():
    """Sample post data structure."""
    return {
        "url": "https://www.kgirls.net/ggor/533949",
        "original_title": "아이브 가을 감춰뒀던 레전드 매력을 발산하는",
        "translated_title": "Ive reveals the legendary charm that was hidden in the fall",
        "category": "",
        "translated_category": "",
        "post_date": "2024.09.25 00:58",
        "likes": 645,
        "media_urls": [
            "https://www.kgirls.net/files/attach/videos/video_01.mp4",
            "https://www.kgirls.net/files/attach/videos/video_02.mp4",
        ],
        "post_description": "아이브 가을 2024 펩시 페스타",
        "translated_description": "Ive Fall 2024 Pepsi Festa",
    }


@pytest.fixture
def sample_download_results():
    """Sample download results structure."""
    return {
        "success": [
            "/path/to/video_01.mp4",
            "/path/to/video_02.mp4",
        ],
        "failed": [],
        "skipped": [],
    }


@pytest.fixture
def sample_media_urls():
    """Sample list of media URLs."""
    return [
        "https://www.kgirls.net/files/attach/videos/video_01.mp4",
        "https://www.kgirls.net/files/attach/videos/video_02.mp4",
        "https://www.kgirls.net/files/attach/images/image_03.jpg",
    ]


# ============================================================
# SAMPLE HTML CONTENT (Embedded fixtures for when files don't exist)
# ============================================================

SAMPLE_SINGLE_POST_HTML = """
<!DOCTYPE html>
<html>
<head><title>Test Post</title></head>
<body>
<div id="content">
    <div class="top_area ngeb">
        <h1 class="np_18px">
            <a href="/ggor/533949">아이브 가을 감춰뒀던 레전드 매력을 발산하는</a>
        </h1>
        <span class="date m_no">2024.09.25 00:58</span>
    </div>
    
    <div class="main_content">
        <video src="/files/attach/videos/video_01.mp4"></video>
        <video src="/files/attach/videos/video_02.mp4"></video>
        <img src="/files/attach/images/image_01.jpg" />
    </div>
    
    <div class="rd_nav fix clear">
        <div class="fr">
            <b class="cmt vo"><em>좋아요</em> <span>645</span></b>
        </div>
    </div>
    
    <div class="og_tag">
        <strong>아이브 가을 2024 펩시 페스타 무대</strong>
    </div>
</div>
</body>
</html>
"""

SAMPLE_BOARD_PAGE_HTML = """
<!DOCTYPE html>
<html>
<head><title>Board Page</title></head>
<body>
<div id="content">
    <div class="bd_lst_wrp">
        <ol class="bd_lst bd_tmb_lst gall_style">
            <li>
                <div class="tmb_wrp">
                    <img class="tmb" src="/files/thumbnails/931/884/320x480.fill.jpg" alt="Post 1" />
                    <a class="hx fixed" href="/ggor/884931"></a>
                </div>
                <p><b>블랙핑크 로제 1열에서 보는 레전드 애티튜드</b></p>
            </li>
            <li>
                <div class="tmb_wrp">
                    <img class="tmb" src="/files/thumbnails/234/786/320x480.fill.jpg" alt="Post 2" />
                    <a class="hx fixed" href="/ggor/786234"></a>
                </div>
                <p><b>워터밤 권은비 경이로운 무브먼트</b></p>
            </li>
            <li>
                <div class="tmb_wrp">
                    <img class="tmb" src="/files/thumbnails/630/782/320x480.fill.jpg" alt="Post 3" />
                    <a class="hx fixed" href="/ggor/782630"></a>
                </div>
                <p><b>권은비 워터밤 Crazy in Love</b></p>
            </li>
        </ol>
    </div>
    
    <form class="bd_pg">
        <span class="pg">
            <strong>1</strong>
            <a href="/ggor?page=2">2</a>
            <a href="/ggor?page=3">3</a>
            <a class="direction next" href="/ggor?page=2"><i class="fa-solid fa-angle-right"></i></a>
        </span>
    </form>
</div>
</body>
</html>
"""

SAMPLE_LIST_PAGE_HTML = """
<!DOCTYPE html>
<html>
<head><title>List Page</title></head>
<body>
<div id="content">
    <div class="bd_lst_wrp">
        <ul class="bd_lst bd_zine">
            <li class="clear">
                <a class="hx" href="/mgall/1203894"></a>
                <div class="rt_area is_tmb">
                    <a href="/mgall/1203894" class="sklist_title">블랙핑크 리사 홍콩 콘서트</a>
                    <div class="tmb_wrp">
                        <img class="tmb" src="/files/thumbnails/894/203/001/100x100.fill.jpg" alt="Post 1" />
                    </div>
                </div>
            </li>
            <li class="clear">
                <a class="hx" href="/mgall/1203852"></a>
                <div class="rt_area is_tmb">
                    <a href="/mgall/1203852" class="sklist_title">프로미스나인 이채영</a>
                    <div class="tmb_wrp">
                        <img class="tmb" src="/files/thumbnails/852/203/001/100x100.fill.jpg" alt="Post 2" />
                    </div>
                </div>
            </li>
        </ul>
    </div>
    
    <form class="bd_pg">
        <span class="pg">
            <strong>1</strong>
            <a href="/mgall?page=2">2</a>
        </span>
    </form>
</div>
</body>
</html>
"""

SAMPLE_SEARCH_PAGE_HTML = """
<!DOCTYPE html>
<html>
<head><title>Search Results</title></head>
<body>
<div id="content">
    <div class="bd_lst_wrp">
        <form class="bd_pg">
            <input type="hidden" name="search_keyword" value="아이브" />
        </form>
        <ol class="bd_lst bd_tmb_lst gall_style">
            <li>
                <div class="tmb_wrp">
                    <img class="tmb" src="/files/thumbnails/123/456/320x480.fill.jpg" alt="Search Result" />
                    <a class="hx fixed" href="/ggor/123456"></a>
                </div>
                <p><b>아이브 검색 결과</b></p>
            </li>
        </ol>
    </div>
</div>
</body>
</html>
"""


# ============================================================
# PYTEST CONFIGURATION
# ============================================================

def pytest_configure(config):
    """Configure pytest with custom markers."""
    config.addinivalue_line("markers", "slow: marks tests as slow (deselect with '-m \"not slow\"')")
    config.addinivalue_line("markers", "network: marks tests that require network (deselect with '-m \"not network\"')")
    config.addinivalue_line("markers", "integration: marks integration tests")
    config.addinivalue_line("markers", "unit: marks unit tests")
