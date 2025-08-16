import requests

class RequestsHelper:

    # def __init__(self, driver):
    #     self.driver = driver

    def make_get_request(self, url, headers=None, params=None):
        """Reusable GET request function"""
        response = requests.get(url, headers=headers, params=params)
        return response

    def make_post_request(self, url, headers=None, json_data=None):
        """Reusable POST request function"""
        response = requests.post(url, headers=headers, json=json_data)
        return response

    def make_put_request(self, url, headers=None, json_data=None):
        """Reusable PUT request function"""
        response = requests.put(url, headers=headers, json=json_data)
        return response

    def make_delete_request(self, url, headers=None, params=None):
        """Reusable DELETE request function"""
        response = requests.delete(url, headers=headers, params=params)
        return response

