# wordpress_client.py

import base64
import requests
from requests.auth import HTTPBasicAuth
from config import WP_URL, WP_USER, WP_PASS


def post_to_wordpress(title: str, content: str) -> dict:
    """WordPress に記事を投稿する"""

    payload = {
        "title": title,
        "content": content,
        "status": "publish",
    }

    response = requests.post(
        f"{WP_URL}/posts",
        auth=HTTPBasicAuth(WP_USER, WP_PASS),
        json=payload,
    )
    response.raise_for_status()
    return response.json()


def upload_image_to_wordpress(image_bytes: bytes, filename="generated.png") -> str:
    """画像を WordPress にアップロードして URL を返す"""

    headers = {
        "Authorization": f"Basic {base64.b64encode(f'{WP_USER}:{WP_PASS}'.encode()).decode()}",
        "Content-Type": "image/png",
        "Content-Disposition": f'attachment; filename="{filename}"',
    }

    response = requests.post(
        f"{WP_URL}/media",
        headers=headers,
        data=image_bytes,
    )
    response.raise_for_status()

    return response.json()["source_url"]
