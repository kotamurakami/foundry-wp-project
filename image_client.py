# image_client.py

import base64
from openai import OpenAI
from azure.identity import DefaultAzureCredential, get_bearer_token_provider


def generate_image_azure(
    endpoint: str,
    scope: str,
    dep_name: str,
    prompt: str,
    size: str = "1536x1024",
    filename: str = "output.png",
) -> bytes:
    """Azure OpenAI (gpt-image-2) で画像生成しローカル保存する"""

    token_provider = get_bearer_token_provider(
        DefaultAzureCredential(),
        scope,
    )

    client = OpenAI(
        base_url=endpoint,
        api_key=token_provider,
    )

    img = client.images.generate(
        model=dep_name,
        prompt=prompt,
        n=1,
        size=size,
    )

    image_bytes = base64.b64decode(img.data[0].b64_json)

    with open(filename, "wb") as f:
        f.write(image_bytes)

    return image_bytes
    