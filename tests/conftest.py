import pytest
from tests.testing import MockConfigManager

@pytest.fixture
def mock_config():
    """Returns a mock ConfigManager instance."""
    return MockConfigManager({
        "model_id": "test-model",
        "platform": "langsmith",
        "api_keys": {"langsmith": "test-key"}
    })
