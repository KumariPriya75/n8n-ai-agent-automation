import os
from dotenv import load_dotenv
import requests

load_dotenv()

LinkedIn_TOKEN = os.getenv("LINKEDIN_TOKEN")
url = "https://api.linkedin.com/v2/userinfo"

headers = {
    "Authorization": f"Bearer {LinkedIn_TOKEN}"
}

response = requests.get(url, headers=headers)
data = response.json()

print(data)





