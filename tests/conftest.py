import os
import pytest

DEFAULT_BASE_URL = "https://batsnuff.github.io/homepage/"


@pytest.fixture(scope="session")
def base_url():
    """Target site; override with BASE_URL env var."""
    return os.environ.get("BASE_URL", DEFAULT_BASE_URL)
