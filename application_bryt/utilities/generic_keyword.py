import json
import os


def write_to_json_file(key, value):
    data = {}
    filename = os.path.join(os.path.dirname(__file__), '..', 'test_data', 'test.json')

    if os.path.exists(filename):
        with open(filename, 'r') as f:
            try:
                data = json.load(f)
            except json.JSONDecodeError:
                data = {}

    if key in data:
        data[key] = value
    else:
        print(f"Warning: Key '{key}' not found in existing data. It will be added.")
        data[key] = value

    with open(filename, 'w') as f:
        json.dump(data, f, indent=4)

def get_elements_text_list(self, by, locator):
    try:
        elements = self.driver.find_elements(by, locator)
        return [element.text for element in elements]
    except Exception as e:
        print(f"Error getting text list from elements: {e}")
        return []