"""
Text Utilities Module - Phase 4: Helper Functions
Handles text translation and filename sanitization.
"""

import re
from deep_translator import GoogleTranslator


# Initialize translator (singleton pattern for efficiency)
_translator = None


def get_translator():
    """Get or create a translator instance."""
    global _translator
    if _translator is None:
        _translator = GoogleTranslator(source='ko', target='en')
    return _translator


def sanitize_filename(filename):
    """
    Remove or replace illegal characters from a filename.
    
    Illegal characters for most file systems:
    - Windows: < > : " / \\ | ? *
    - Also remove control characters and leading/trailing dots/spaces
    
    Args:
        filename (str): The original filename or folder name
        
    Returns:
        str: Sanitized filename safe for all major file systems
    """
    if not filename:
        return "untitled"
    
    # Replace illegal characters with underscores
    # Windows forbidden: < > : " / \ | ? *
    illegal_chars = r'[<>:"/\\|?*]'
    sanitized = re.sub(illegal_chars, '_', filename)
    
    # Remove control characters (ASCII 0-31)
    sanitized = re.sub(r'[\x00-\x1f\x7f]', '', sanitized)
    
    # Remove leading/trailing spaces and dots
    sanitized = sanitized.strip('. ')
    
    # Replace multiple consecutive spaces/underscores with single one
    sanitized = re.sub(r'[_\s]+', '_', sanitized)
    
    # Limit length to 200 characters (leaving room for extensions and numbering)
    if len(sanitized) > 200:
        sanitized = sanitized[:200].rstrip('_')
    
    # If after all this we have an empty string, use default
    if not sanitized:
        return "untitled"
    
    return sanitized


def translate_text(text, src='ko', dest='en'):
    """
    Translate text from source language to destination language.
    
    Args:
        text (str): Text to translate
        src (str): Source language code (default: 'ko' for Korean)
        dest (str): Destination language code (default: 'en' for English)
        
    Returns:
        str: Translated text, or original text if translation fails
    """
    if not text or not text.strip():
        return ""
    
    try:
        translator = GoogleTranslator(source=src, target=dest)
        result = translator.translate(text)
        return result
    except Exception as e:
        print(f"⚠ Translation failed: {e}")
        print(f"⚠ Returning original text: {text[:50]}...")
        return text


def translate_post_data(post_data):
    """
    Translate all Korean text fields in a post data dictionary.
    
    Args:
        post_data (dict): Post data with Korean text fields
        
    Returns:
        dict: Same dictionary with translated fields populated
    """
    if not post_data:
        return post_data
    
    print("\n" + "=" * 60)
    print("TRANSLATING POST DATA")
    print("=" * 60)
    
    # Translate title
    if post_data.get('original_title'):
        print(f"Translating title...")
        post_data['translated_title'] = translate_text(post_data['original_title'])
        print(f"✓ {post_data['original_title'][:40]}...")
        print(f"  → {post_data['translated_title'][:40]}...")
    
    # Translate category (if present)
    if post_data.get('category'):
        print(f"Translating category...")
        post_data['translated_category'] = translate_text(post_data['category'])
        print(f"✓ {post_data['category']} → {post_data['translated_category']}")
    
    # Translate description (if present)
    if post_data.get('post_description'):
        print(f"Translating description...")
        post_data['translated_description'] = translate_text(post_data['post_description'])
        print(f"✓ {post_data['post_description'][:40]}...")
        print(f"  → {post_data['translated_description'][:40]}...")
    
    print("=" * 60)
    
    return post_data


# Test function
def test_text_utils():
    """Test the text utilities functions."""
    print("=" * 60)
    print("TEXT UTILITIES TEST")
    print("=" * 60)
    
    # Test sanitization
    print("\n1. Testing filename sanitization:")
    test_cases = [
        "레드벨벳 아이린 스춤 너무 짧은 원피스",
        "filename/with:illegal*characters?",
        "<script>alert('test')</script>",
        "   spaces   and   dots...   ",
        "A" * 250,  # Long filename
    ]
    
    for test in test_cases:
        result = sanitize_filename(test)
        print(f"  '{test[:50]}...' → '{result[:50]}...'")
    
    # Test translation
    print("\n2. Testing translation:")
    korean_text = "아이브 가을 감춰뒀던 레전드 매력을 발산하는"
    print(f"  Original: {korean_text}")
    translated = translate_text(korean_text)
    print(f"  Translated: {translated}")
    
    print("\n" + "=" * 60)
    print("✓ Text utilities test complete!")
    print("=" * 60)


if __name__ == "__main__":
    test_text_utils()
