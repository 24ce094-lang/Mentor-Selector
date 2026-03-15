import re
from urllib.parse import urlparse, urljoin

EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")

class Normalizer:
    @staticmethod
    def normalize_name(name: str) -> str:
        if not name:
            return ""
        return " ".join(part.strip() for part in name.split())

    @staticmethod
    def normalize_email(email: str) -> str:
        if not email:
            return ""
        email = email.strip().lower()
        return email if EMAIL_RE.match(email) else ""

    @staticmethod
    def normalize_url(url: str, base: str = "") -> str:
        if not url:
            return ""
        url = url.strip()
        try:
            parsed = urlparse(url)
            if not parsed.netloc and base:
                return urljoin(base, url)
            return url
        except Exception:
            return ""

    @staticmethod
    def normalize_text(s: str) -> str:
        if not s:
            return ""
        return " ".join(s.split())
