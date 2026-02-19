"""Tests for HTTP client."""
import pytest
from unittest.mock import Mock, patch
from src.common.http_client import HTTPClient


class TestHTTPClient:
    """Test HTTP client functionality."""
    
    def test_client_initialization(self):
        """Test HTTP client initialization."""
        client = HTTPClient(base_url="https://example.com")
        assert client.base_url == "https://example.com"
        assert client.timeout == 30
        client.close()
    
    def test_custom_timeout(self):
        """Test custom timeout setting."""
        client = HTTPClient(timeout=60)
        assert client.timeout == 60
        client.close()
    
    def test_session_creation(self):
        """Test session is created with proper headers."""
        client = HTTPClient()
        assert client.session is not None
        assert "User-Agent" in client.session.headers
        client.close()


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
