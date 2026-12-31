"""An agent that creates images and saves them in the images folder.

Images are billed separately from the chat model.

Run: python 01-generative-ai/03-tools/07-image-generation/agent.py
"""

import base64
import os
from pathlib import Path

from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import (
    ImageGenTool,
    PromptAgentDefinition,
)
from azure.identity import DefaultAzureCredential
from dotenv import load_dotenv
from openai import omit

load_dotenv()

project_endpoint = os.environ["PROJECT_ENDPOINT"]
model_deployment_name = os.environ["MODEL_DEPLOYMENT_NAME"]
foundry_agent_name = os.environ["FOUNDRY_AGENT_NAME"]
image_deployment_name = os.environ["IMAGE_DEPLOYMENT_NAME"]

images_folder = Path(__file__).parent / "images"
images_folder.mkdir(exist_ok=True)

# Create the AIProjectClient to interact with the Foundry project.
project = AIProjectClient(
    endpoint=project_endpoint,
    credential=DefaultAzureCredential(),
    allow_preview=True,
)

# Save an agent with the image generation tool (or add a new version).
agent = project.agents.create_version(
    agent_name=foundry_agent_name,
    definition=PromptAgentDefinition(
        model=model_deployment_name,
        instructions=(
            "You are an IT support assistant for Zynsys, an IT company."
            " Create clear, simple images for staff."
        ),
        tools=[
            ImageGenTool(quality="low", size="1024x1024"),
        ],
    ),
)

client = project.get_openai_client(agent_name=agent.name)

# Chat until the user types 'exit'. The response ID carries the conversation.
previous_response_id = omit
print(
    "Try: Create a poster reminding Zynsys staff to lock their screens."
    " (type 'exit' to quit)"
)
while (prompt := input("\nYou: ").strip()).lower() != "exit":
    if not prompt:
        continue
    response = client.responses.create(
        input=prompt,
        previous_response_id=previous_response_id,
        # This header names the image model deployment to use.
        extra_headers={"x-ms-oai-image-generation-deployment": image_deployment_name},
    )
    previous_response_id = response.id

    # Images are returned as base64 text, so decode them before saving.
    for item in response.output:
        if item.type == "image_generation_call" and item.result:
            path = images_folder / f"{item.id}.png"
            path.write_bytes(base64.b64decode(item.result))
            print(f"Saved {path}")
    print(response.output_text)
