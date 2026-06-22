from dotenv import load_dotenv
import os
import pytest

from utils.client import DiskClient

load_dotenv()

TOKEN = os.getenv("YANDEX_TOKEN")

BASE_URL = "https://cloud-api.yandex.net/v1/disk"


@pytest.fixture
def client():
    if not TOKEN:
        pytest.skip("YANDEX_TOKEN не задан в .env")

    headers = {
        "Authorization": f"OAuth {TOKEN}",
    }

    return DiskClient(BASE_URL, headers)