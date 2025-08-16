from ...config.config_reader_api import ConfigReaderAPI
from ...utilities.request_helper import *

from ...utilities.headers_builder import build_headers
from ...utilities.payload_builder import *
# from pageobject.base_page_api import BasePageApi

class ProductAPI:

    def __init__(self, request=None):

        config = ConfigReaderAPI()
        self.env = "DEV"
        if request:
            self.env = request.config.getoption("--env")

        self.base_url = config.get(self.env, "url").rstrip('/')
        # self.get_endpoint = config.get(self.env, "get_products_endpoint")
        # self.post_endpoint = config.get(self.env, "create_product_endpoint")
        self.headers = build_headers(self.env)
        self.product_data = load_product_payload()
        self.product_id = self.product_data['id']

    def get_all_products(self):
        url = f"{self.base_url}/products"
        response = self.request_helper.make_get_request(url, headers=self.headers)
        return response.json()

    def is_product_exist(self):
        all_products = self.get_all_products()
        for product in all_products:
            if isinstance(product, dict) and product.get('title') == self.product_data.get('title'):
                return True
        return False

    def create_product(self):
        product_exists = self.is_product_exist()
        print("product_exists: ", product_exists)

        if not product_exists:
            url = f"{self.base_url}/products"
            response = self.request_helper.make_post_request(url, headers=self.headers, json_data=self.product_data)
            return response.status_code, response.json()
        else:
            return "NA", {"message": "Product already exists"}

    def add_product(self, payload):
        url = f"{self.base_url}/products"
        response = requests.post(url, json=payload, headers=self.headers)
        return response