"""Extract text from an image using the Responses API.

Run: python 01-generative-ai/01-model-calls/responses_image_input.py
"""

import base64
import os
from pathlib import Path

from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

azure_openai_endpoint = os.environ["AZURE_OPENAI_ENDPOINT"]
model_deployment_name = os.environ["MODEL_DEPLOYMENT_NAME"]
api_key = os.environ.get("API_KEY")

# Use the API key if set, otherwise Entra ID.
token_provider = get_bearer_token_provider(
    DefaultAzureCredential(), "https://ai.azure.com/.default"
)
client = OpenAI(base_url=azure_openai_endpoint, api_key=api_key or token_provider)

# Local images are sent inline as a base64 data URL.
image_path = Path(__file__).parent / "images" / "roads.jpg"
image_base64 = base64.b64encode(image_path.read_bytes()).decode("utf-8")

response = client.responses.create(
    model=model_deployment_name,
    input=[
        {
            "role": "user",
            "content": [
                {
                    "type": "input_text",
                    "text": "Extract the text from this image. Return only the text.",
                },
                {
                    "type": "input_image",
                    "image_url": f"data:image/jpeg;base64,{image_base64}",
                    "detail": "auto",
                },
            ],
        }
    ],
)
print(response.output_text)
