import logging

log = logging.getLogger(__name__)

SAHARASOLU_DOMAIN = 'saharasolu.com'


def is_saharasolu_url(url: str) -> bool:
    """Check if the URL points to a Saharasolu API endpoint."""
    return SAHARASOLU_DOMAIN in url
