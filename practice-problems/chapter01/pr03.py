"""
Install an external module and use it to perform an operation of your interest.
"""

import requests

response = requests.get("http://github.com")

print(response.status_code)