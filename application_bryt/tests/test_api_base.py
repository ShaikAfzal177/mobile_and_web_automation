import pytest
from ..config.config_reader_api import ConfigReaderAPI
from ..utilities.request_helper import RequestsHelper

@pytest.mark.usefixtures("driver")
class TestApiBase:

    @pytest.fixture(autouse=True)
    def setup_api_env(self, driver):
        self.driver = driver
        self.api_config = ConfigReaderAPI()
        self.request_helper = RequestsHelper()