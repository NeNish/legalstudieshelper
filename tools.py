import requests
import json
from dotenv import load_dotenv
from os import getenv

load_dotenv()

def retrieveLatestLegalNews():
    url = "https://google.serper.dev/news"

    payload = json.dumps({
    "q": "Latest Indian Legal News",
    "gl": "in"
    })
    headers = {
    'X-API-KEY': getenv("SERPER_API_KEY"),
    'Content-Type': 'application/json'
    }

    response = requests.request("POST", url, headers=headers, data=payload)

    return response.text


if __name__ == "__main__":
    print(retrieveLatestLegalNews())