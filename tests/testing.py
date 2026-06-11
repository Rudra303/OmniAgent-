class MockConfigManager:
    """Mock ConfigManager for testing purposes."""
    def __init__(self, mock_config: dict = None):
        self._config = mock_config or {}

    def get(self, key, default=None):
        return self._config.get(key, default)

    def set(self, key, value):
        self._config[key] = value

    def get_api_key(self, platform):
        return self._config.get("api_keys", {}).get(platform)

    def set_api_key(self, platform, api_key):
        if "api_keys" not in self._config:
            self._config["api_keys"] = {}
        self._config["api_keys"][platform] = api_key
