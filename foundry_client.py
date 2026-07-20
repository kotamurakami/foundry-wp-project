# foundry_client.py

from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient


def create_with_foundry(
    endpoint: str,
    agent_name: str,
    version: str,
    subject: str,
    body: str,
) -> str:
    """Foundry エージェントを使って要約を生成する"""

    project_client = AIProjectClient(
        endpoint=endpoint,
        credential=DefaultAzureCredential(),
    )

    prompt = f"""
        【件名】
        {subject}

        【本文】
        {body}
    """

    openai_client = project_client.get_openai_client()

    response = openai_client.responses.create(
        input=[{"role": "user", "content": prompt}],
        extra_body={
            "agent_reference": {
                "name": agent_name,
                "version": version,
                "type": "agent_reference",
            }
        },
    )

    return response.output_text
