"""Tests for parser utilities."""
import pytest
from bs4 import BeautifulSoup
from src.common.parser import Parser


class TestParser:
    """Test HTML parsing utilities."""
    
    def test_parse_html(self):
        """Test HTML parsing."""
        html = "<html><body><p>Test</p></body></html>"
        soup = Parser.parse_html(html)
        assert soup.find("p").text == "Test"
    
    def test_extract_text(self):
        """Test text extraction."""
        html = "<p>  Hello   World  </p>"
        soup = Parser.parse_html(html)
        text = Parser.extract_text(soup.find("p"))
        assert text == "Hello World"
    
    def test_extract_attribute(self):
        """Test attribute extraction."""
        html = '<a href="http://example.com">Link</a>'
        soup = Parser.parse_html(html)
        href = Parser.extract_attribute(soup.find("a"), "href")
        assert href == "http://example.com"
    
    def test_find_element(self):
        """Test element finding with selector."""
        html = '<div class="container"><p class="text">Hello</p></div>'
        soup = Parser.parse_html(html)
        element = Parser.find_element(soup, "p.text")
        assert element is not None
        assert element.text == "Hello"
    
    def test_find_elements(self):
        """Test finding multiple elements."""
        html = "<ul><li>Item 1</li><li>Item 2</li><li>Item 3</li></ul>"
        soup = Parser.parse_html(html)
        items = Parser.find_elements(soup, "li")
        assert len(items) == 3
    
    def test_clean_text(self):
        """Test text cleaning."""
        text = "  Hello\n\nWorld\t\tTest  "
        cleaned = Parser.clean_text(text)
        assert cleaned == "Hello World Test"
    
    def test_extract_emails(self):
        """Test email extraction."""
        text = "Contact us at test@example.com or support@example.com"
        emails = Parser.extract_emails(text)
        assert len(emails) == 2
        assert "test@example.com" in emails


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
