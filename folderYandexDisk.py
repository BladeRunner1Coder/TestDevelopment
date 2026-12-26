import requests
import os
from dotenv import load_dotenv


class YandexDisk:
    urlYD = "https://cloud-api.yandex.net"

    def __init__(self, your_token):
        if not your_token:
            raise ValueError("No token provided!")
        self.headers = {"Authorization": f"OAuth {your_token}"}

    def create_folder(self, folder_name):
        url = f"{self.urlYD}/v1/disk/resources"
        response = requests.put(url=url, headers=self.headers, params={"path": f"/{folder_name}"})
        if response.status_code == 201:
            return "Folder was created successfully!"
        elif response.status_code == 409:
            return "Folder already exists!"
        else:
            return f"Error {response.status_code}"

    def check_folder(self, folder_name):
        url = f"{self.urlYD}/v1/disk/resources"
        response = requests.get(url=url, headers=self.headers, params={"path": "/"})
        if response.status_code == 200:
            items = response.json().get("_embedded", {}).get("items", [])
            if any(item["name"] for item in items if item["name"] == folder_name and item.get("type") == "dir"):
                return "Folder exists!"
            else:
                return "Folder does not exist!"
        else:
            return f"Error {response.status_code}"


if __name__ == '__main__':
    load_dotenv()
    token = os.getenv("TOKEN")
    folder = "Test_folder"
    YD = YandexDisk(token)
    print(YD.create_folder(folder))
    print(YD.check_folder(folder))