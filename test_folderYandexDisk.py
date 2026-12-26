import pytest
import os
from dotenv import load_dotenv
import requests
from folderYandexDisk import YandexDisk


class TestYandexDisk:
    @pytest.fixture(scope="class")
    def prepare_class(self):
        load_dotenv()
        token = os.getenv("TOKEN")
        yd = YandexDisk(token)
        yield yd
        requests.delete(url=f"{yd.urlYD}/v1/disk/resources", headers=yd.headers, params={"path": "/Test_folder", "permanently": "true"})

    def test_create_folder(self, prepare_class):
        assert prepare_class.create_folder("Test_folder") == "Folder was created successfully!"

    def test_create_existing_folder(self, prepare_class):
        assert prepare_class.create_folder("Test_folder") == "Folder already exists!"

    def test_check_existing_folder(self, prepare_class):
        assert prepare_class.check_folder("Test_folder") == "Folder exists!"

    def test_check_nonexisting_folder(self, prepare_class):
        assert prepare_class.check_folder("No_folder") == "Folder does not exist!"

    @pytest.mark.parametrize("no_token", ["", None])
    def test_missing_token(self, no_token):
        with pytest.raises(ValueError, match="No token provided!"):
            YandexDisk(no_token)

    def test_bad_token_create_folder(self):
        bad_yd = YandexDisk("bad_token_123456")
        assert bad_yd.create_folder("Test_folder") == "Error 401"

    def test_bad_token_check_folder(self):
        bad_yd = YandexDisk("bad_token_123456")
        assert bad_yd.check_folder("Test_folder") == "Error 401"