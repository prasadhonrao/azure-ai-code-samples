"""
Run Python in a Foundry-managed Code Interpreter container.

See the repository README for setup and usage.
"""

import os
import sys

from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from dotenv import load_dotenv
from openai import OpenAI

TOKEN_SCOPE = "https://cognitiveservices.azure.com/.default"


def main() -> None:
    load_dotenv()
    endpoint = os.getenv("FOUNDRY_OPENAI_ENDPOINT")
    deployment = os.getenv("MODEL_DEPLOYMENT_NAME")
    if not endpoint or not deployment:
        sys.exit(
            "Missing configuration. Set FOUNDRY_OPENAI_ENDPOINT and "
            "MODEL_DEPLOYMENT_NAME in .env or your environment."
        )

    token_provider = get_bearer_token_provider(
        DefaultAzureCredential(), TOKEN_SCOPE
    )
    with OpenAI(api_key=token_provider, base_url=endpoint) as client:
        response = client.responses.create(
            model=deployment,
            input=(
                "Use Python to calculate the mean and median of "
                "[12, 19, 23, 25, 30, 42, 55]. Show the results."
            ),
            tools=[{"type": "code_interpreter", "container": {"type": "auto"}}],
        )

    if response.status != "completed":
        sys.exit(
            f"Response did not complete: {response.status} "
            f"({response.error or response.incomplete_details})"
        )

    calls = [item for item in response.output if item.type == "code_interpreter_call"]
    if not calls:
        sys.exit(
            "The model did not invoke Code Interpreter; try running the example again."
        )

    for call in calls:
        if call.status != "completed" or not call.code:
            sys.exit(f"Code Interpreter did not complete successfully: {call.status}")
        print(f"Generated Python:\n{call.code}\n")
    print(f"Answer:\n{response.output_text}")


if __name__ == "__main__":
    main()
