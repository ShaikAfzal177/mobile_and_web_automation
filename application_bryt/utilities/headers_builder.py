from ..config.config_reader_api import ConfigReaderAPI
config = ConfigReaderAPI()

def build_headers(env: str = "DEV"):
    return {
        # "Content-Type": config.get(env, "content_type")
        "Content-Type": "testdata"
    }

def build_headers_new(env: str = "DEV"):
    return {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {config.get_auth_token()}"
        }