# text_processing.py

def split_sections(out_body: str) -> dict:
    """本文を intro / middle / ending に分割する"""
    lines = out_body.split("\n")
    intro, middle, ending = [], [], []
    mode = "intro"
    total_lines = len(lines)

    for i, line in enumerate(lines):
        if "やめさせてもらうわ" in line and i > total_lines * 0.8:
            mode = "ending"

        if mode == "intro":
            intro.append(line)
            if len(intro) >= 2:
                mode = "middle"
        elif mode == "middle":
            middle.append(line)
        else:
            ending.append(line)

    return {
        "intro": "\n".join(intro),
        "middle": "\n".join(middle),
        "ending": "\n".join(ending),
    }


def split_conversation_pairs(middle_text: str, name_a: str, name_b: str):
    """middle の会話を name_a → name_b のペアに分割する"""
    lines = [l for l in middle_text.split("\n") if l.strip()]
    pairs = []
    current_pair = []

    for line in lines:
        if line.startswith(name_a):
            if current_pair:
                pairs.append(current_pair)
            current_pair = [line]

        elif line.startswith(name_b):
            current_pair.append(line)
            pairs.append(current_pair)
            current_pair = []

        else:
            if current_pair:
                current_pair.append(line)

    if current_pair:
        pairs.append(current_pair)

    return pairs


def insert_images_into_body(out_body: str, image_urls: dict, name_a: str, name_b: str) -> str:
    """本文の middle に画像タグを挿入する"""
    sections = split_sections(out_body)
    pairs = split_conversation_pairs(sections["middle"], name_a, name_b)

    merged_middle = []

    for i, pair in enumerate(pairs):
        merged_middle.extend(pair)

        if i < len(image_urls["middle"]):
            merged_middle.append(
                f'<img src="{image_urls["middle"][i]}" '
                'style="max-width:100%; height:auto; display:block; margin:20px 0;" />'
            )

    merged_middle_text = "\n".join(merged_middle)

    return (
        sections["intro"] + "\n\n" +
        merged_middle_text + "\n\n" +
        sections["ending"]
    )


def generate_prompt_from_pair(pair, style_prompt: str) -> str:
    """会話ペアから画像生成プロンプトを作成"""
    text = " ".join(pair)[:200]
    return f"{style_prompt} 会話内容：{text}"
