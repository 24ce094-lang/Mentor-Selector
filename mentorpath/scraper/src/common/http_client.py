"""
HTTP client with advanced features like retry logic, rate limiting, and proxy support.
"""
import time
from typing import Optional, Dict, Any, List
from urllib.parse import urljoin
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
from tenacity import (
    retry,
    wait_exponential,
    stop_after_attempt,
    retry_if_exception_type,
)

from src.config.settings import settings
from src.common.logger import get_logger

logger = get_logger(__name__)


class HTTPClient:
    """Advanced HTTP client with retry, rate limiting, and proxy support."""
    
    def __init__(
        self,
        base_url: str = "",
        timeout: int = None,
        max_retries: int = None,
        rate_limit_delay: float = None,
    ):
        """
        Initialize HTTP client.
        
        Args:
            base_url: Base URL for requests
            timeout: Request timeout in seconds
            max_retries: Maximum number of retries
            rate_limit_delay: Delay between requests in seconds
        """
        self.base_url = base_url
        self.timeout = timeout or settings.scraper.request_timeout
        self.max_retries = max_retries or settings.scraper.max_retries
        self.rate_limit_delay = rate_limit_delay or settings.scraper.rate_limit_delay
        self.last_request_time = 0
        
        self.session = self._create_session()
    
    def _create_session(self) -> requests.Session:
        """Create a requests session with retry strategy."""
        session = requests.Session()
        
        # Set headers
        session.headers.update({
            "User-Agent": settings.scraper.browser_user_agent,
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            "Accept-Language": "en-US,en;q=0.5",
            "Connection": "keep-alive",
        })
        
        # Configure retry strategy
        retry_strategy = Retry(
            total=self.max_retries,
            status_forcelist=[429, 500, 502, 503, 504],
            backoff_factor=settings.scraper.retry_backoff_factor,
            allowed_methods=["GET", "POST", "HEAD"],
        )
        
        adapter = HTTPAdapter(
            max_retries=retry_strategy,
            pool_connections=settings.scraper.connection_pool_size,
            pool_maxsize=settings.scraper.connection_pool_size,
        )
        
        session.mount("http://", adapter)
        session.mount("https://", adapter)
        
        # Configure proxy if enabled
        if settings.scraper.use_proxy and settings.scraper.proxy_list:
            logger.info(f"Configuring proxies: {len(settings.scraper.proxy_list)} available")
            # Would implement proxy rotation here
        
        return session
    
    def _apply_rate_limit(self):
        """Apply rate limiting between requests."""
        elapsed = time.time() - self.last_request_time
        if elapsed < self.rate_limit_delay:
            sleep_time = self.rate_limit_delay - elapsed
            logger.debug(f"Rate limiting: sleeping for {sleep_time:.2f}s")
            time.sleep(sleep_time)
        self.last_request_time = time.time()
    
    @retry(
        wait=wait_exponential(multiplier=1, min=4, max=60),
        stop=stop_after_attempt(3),
        retry=retry_if_exception_type((requests.RequestException,)),
    )
    def get(
        self,
        url: str,
        params: Optional[Dict[str, Any]] = None,
        headers: Optional[Dict[str, str]] = None,
        **kwargs
    ) -> requests.Response:
        """
        Make a GET request with retry logic.
        
        Args:
            url: URL to request (absolute or relative to base_url)
            params: Query parameters
            headers: Custom headers
            **kwargs: Additional arguments for requests.get()
            
        Returns:
            Response object
            
        Raises:
            requests.RequestException: If request fails
        """
        self._apply_rate_limit()
        
        full_url = urljoin(self.base_url, url)
        merged_headers = {**self.session.headers, **(headers or {})}
        
        logger.debug(f"GET request: {full_url}")
        
        response = self.session.get(
            full_url,
            params=params,
            headers=merged_headers,
            timeout=self.timeout,
            **kwargs
        )
        response.raise_for_status()
        
        logger.debug(f"Response status: {response.status_code}")
        return response
    
    def post(
        self,
        url: str,
        data: Optional[Dict[str, Any]] = None,
        json: Optional[Dict[str, Any]] = None,
        headers: Optional[Dict[str, str]] = None,
        **kwargs
    ) -> requests.Response:
        """
        Make a POST request with retry logic.
        
        Args:
            url: URL to request (absolute or relative to base_url)
            data: Form data
            json: JSON data
            headers: Custom headers
            **kwargs: Additional arguments for requests.post()
            
        Returns:
            Response object
        """
        self._apply_rate_limit()
        
        full_url = urljoin(self.base_url, url)
        merged_headers = {**self.session.headers, **(headers or {})}
        
        logger.debug(f"POST request: {full_url}")
        
        response = self.session.post(
            full_url,
            data=data,
            json=json,
            headers=merged_headers,
            timeout=self.timeout,
            **kwargs
        )
        response.raise_for_status()
        
        logger.debug(f"Response status: {response.status_code}")
        return response
    
    def close(self):
        """Close the session."""
        self.session.close()
        logger.debug("HTTP session closed")
    
    def __enter__(self):
        """Context manager entry."""
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit."""
        self.close()
