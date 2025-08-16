import pytest
# from pageobject.api.product_api import ProductAPI
from ...tests.test_web_base import TestWebBase
from ...utilities.payload_builder import *

# api = ProductAPI()

class TestCaseProduct(TestWebBase):

    @pytest.mark.api_tc1
    def test_create_product(self):
        status_code, response = self.product_api.create_product()
        print(f"Status Code : {status_code} and response is: {response}")

        if not response.get("message") == 'Product already exists':
            assert status_code == 200
            assert response.get("title") == self.product_api.product_data.get("title")
    # test_create_product()

    @pytest.mark.api_tc2
    def test_add_product_success(self):
        payload = generate_product_payload()
        response = self.product_api.add_product(payload)
        assert response.status_code == 201
        assert "id" in response.json()
        assert response.json()["name"] == payload["name"]