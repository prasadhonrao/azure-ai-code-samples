"""The model creates images and this script saves them in the images folder.

Images are billed separately from the chat model.

Run: python 01-generative-ai/03-tools/07-image-generation/model.py
"""

import base64
import os
from pathlib import Path

from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from dotenv import load_dotenv
from openai import OpenAI, omit

load_dotenv()

azure_openai_endpoint = os.environ["AZURE_OPENAI_ENDPOINT"]
model_deployment_name = os.environ["MODEL_DEPLOYMENT_NAME"]
image_deployment_name = os.environ["IMAGE_DEPLOYMENT_NAME"]
api_key = os.environ.get("API_KEY")

images_folder = Path(__file__).parent / "images"
images_folder.mkdir(exist_ok=True)

# Use the API key if set, otherwise Entra ID.
token_provider = get_bearer_token_provider(
    DefaultAzureCredential(), "https://ai.azure.com/.default"
)
client = OpenAI(base_url=azure_openai_endpoint, api_key=api_key or token_provider)

# Chat until the user types 'exit'. The response ID carries the conversation.
previous_response_id = omit
print(
    "Try: Create a poster reminding Zynsys staff to lock their screens."
    " (type 'exit' to quit)"
)
while (prompt := input("\nYou: ").strip()).lower() != "exit":
    if not prompt:
        continue
    # The image generation tool is attached to each request.
    response = client.responses.create(
        model=model_deployment_name,
        instructions=(
            "You are an IT support assistant for Zynsys, an IT company."
            " Create clear, simple images for staff."
        ),
        input=prompt,
        tools=[{"type": "image_generation", "quality": "low", "size": "1024x1024"}],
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
