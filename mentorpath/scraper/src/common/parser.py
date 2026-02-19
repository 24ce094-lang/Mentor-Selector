"""
HTML parsing utilities using BeautifulSoup.

Provides common parsing patterns and utilities for web scraping.
"""
from typing import Optional, List, Dict, Any
from bs4 import BeautifulSoup, Tag
from urllib.parse import urljoin
import re

from src.common.logger import get_logger

logger = get_logger(__name__)


class Parser:
    """HTML parsing utilities."""
    
    @staticmethod
    def parse_html(html_content: str, parser: str = "html.parser") -> BeautifulSoup:
        """
        Parse HTML content.
        
        Args:
            html_content: HTML string to parse
            parser: BeautifulSoup parser (default: html.parser)
            
        Returns:
            BeautifulSoup object
        """
        return BeautifulSoup(html_content, parser)
    
    @staticmethod
    def extract_text(element: Tag) -> str:
        """
        Extract and clean text from element.
        
        Args:
            element: BeautifulSoup Tag
            
        Returns:
            Cleaned text string
        """
        if not element:
            return ""
        
        text = element.get_text(separator=" ", strip=True)
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text)
        return text.strip()
    
    @staticmethod
    def extract_attribute(element: Tag, attr: str, default: str = "") -> str:
        """
        Extract attribute value from element.
        
        Args:
            element: BeautifulSoup Tag
            attr: Attribute name
            default: Default value if attribute not found
            
        Returns:
            Attribute value or default
        """
        if not element:
            return default
        
        value = element.get(attr)
        return value if value else default
    
    @staticmethod
    def extract_url(element: Tag, attr: str = "href", base_url: str = "") -> str:
        """
        Extract URL from element, handling relative URLs.
        
        Args:
            element: BeautifulSoup Tag
            attr: Attribute name (usually 'href' or 'src')
            base_url: Base URL for relative URL resolution
            
        Returns:
            Absolute URL or empty string
        """
        url = Parser.extract_attribute(element, attr)
        if url and base_url:
            return urljoin(base_url, url)
        return url
    
    @staticmethod
    def find_element(
        soup: BeautifulSoup,
        selector: str,
        attribute: str = None,
    ) -> Optional[Any]:
        """
        Find element using CSS selector and optionally extract attribute.
        
        Args:
            soup: BeautifulSoup object
            selector: CSS selector
            attribute: Optional attribute to extract
            
        Returns:
            Element, attribute value, or None
        """
        element = soup.select_one(selector)
        
        if not element:
            return None
        
        if attribute:
            return Parser.extract_attribute(element, attribute)
        
        return element
    
    @staticmethod
    def find_elements(
        soup: BeautifulSoup,
        selector: str,
    ) -> List[Tag]:
        """
        Find all elements matching CSS selector.
        
        Args:
            soup: BeautifulSoup object
            selector: CSS selector
            
        Returns:
            List of matching elements
        """
        return soup.select(selector)
    
    @staticmethod
    def extract_table(table_element: Tag) -> List[Dict[str, str]]:
        """
        Extract table data into list of dictionaries.
        
        Args:
            table_element: BeautifulSoup table element
            
        Returns:
            List of dictionaries with table data
        """
        headers = []
        rows = []
        
        # Extract headers
        for th in table_element.find_all("th"):
            headers.append(Parser.extract_text(th))
        
        # Extract rows
        for tr in table_element.find_all("tr")[1:]:  # Skip header row
            cells = tr.find_all(["td", "th"])
            row_data = {}
            for i, cell in enumerate(cells):
                if i < len(headers):
                    row_data[headers[i]] = Parser.extract_text(cell)
            if row_data:
                rows.append(row_data)
        
        return rows
    
    @staticmethod
    def clean_text(text: str) -> str:
        """
        Clean and normalize text.
        
        Args:
            text: Text to clean
            
        Returns:
            Cleaned text
        """
        if not text:
            return ""
        
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text)
        # Remove special characters but keep common ones
        text = re.sub(r'[\n\r\t]+', ' ', text)
        # Trim
        return text.strip()
    
    @staticmethod
    def extract_numbers(text: str) -> List[float]:
        """
        Extract all numbers from text.
        
        Args:
            text: Text to extract numbers from
            
        Returns:
            List of numbers
        """
        matches = re.findall(r'-?\d+\.?\d*', text)
        return [float(m) for m in matches if m]
    
    @staticmethod
    def extract_emails(text: str) -> List[str]:
        """
        Extract email addresses from text.
        
        Args:
            text: Text to search
            
        Returns:
            List of email addresses
        """
        pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
        return re.findall(pattern, text)
    
    @staticmethod
    def extract_links(soup: BeautifulSoup, base_url: str = "") -> List[Dict[str, str]]:
        """
        Extract all links from page.
        
        Args:
            soup: BeautifulSoup object
            base_url: Base URL for relative links
            
        Returns:
            List of dicts with 'url' and 'text' keys
        """
        links = []
        for a in soup.find_all("a", href=True):
            url = Parser.extract_url(a, "href", base_url)
            text = Parser.extract_text(a)
            if url:
                links.append({
                    "url": url,
                    "text": text or "",
                })
        
        return links
