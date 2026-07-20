# main.py

import json

from config import (
    AI_PROJECT_ENDPOINT,
    AGENT_NAME,
    AGENT_VERSION,
    AZURE_OPENAI_ENDPOINT,
    AZURE_OPENAI_SCOPE,
    IMAGE_DEPLOYMENT_NAME,
    IMAGE_SIZE,
    NAME_A,
    NAME_B,
    STYLE_PROMPT,
)
from foundry_client import create_with_foundry
from text_processing import (
    split_sections,
    split_conversation_pairs,
    insert_images_into_body,
    generate_prompt_from_pair,
)
from image_client import generate_image_azure
from wordpress_client import post_to_wordpress, upload_image_to_wordpress


def main():
    subject = "うんこの秘密"
    body = ""

    # Foundry 要約生成
    content = create_with_foundry(
        AI_PROJECT_ENDPOINT,
        AGENT_NAME,
        AGENT_VERSION,
        subject,
        body,
    )

    print("\n=== Foundry要約 ===")
    print(content)

    response = json.loads(content)
    out_title = response["out_title"]
    out_body = response["out_body"]

    sections = split_sections(out_body)
    pairs = split_conversation_pairs(sections["middle"], NAME_A, NAME_B)

    middle_urls = []

    for i, pair in enumerate(pairs):
        prompt = generate_prompt_from_pair(pair, STYLE_PROMPT)
        img_bytes = generate_image_azure(
            AZURE_OPENAI_ENDPOINT,
            AZURE_OPENAI_SCOPE,
            IMAGE_DEPLOYMENT_NAME,
            prompt,
            size=IMAGE_SIZE,
            filename=f"middle_{i+1}.png",
        )
        url = upload_image_to_wordpress(img_bytes, f"middle_{i+1}.png")
        middle_urls.append(url)

    body_with_images = insert_images_into_body(
        out_body,
        {"middle": middle_urls},
        NAME_A,
        NAME_B,
    )

    result = post_to_wordpress(out_title, body_with_images)
    print("\n=== WordPress投稿結果 ===")
    print(result)


if __name__ == "__main__":
    main()
