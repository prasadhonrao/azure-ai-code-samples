"""
Chat using a remote MCP server to retrieve Microsoft Learn documentation.

See this folder's README for setup and usage.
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

    print("Ask a question about Microsoft documentation.")
    print("For example: How do Azure Functions managed identities work?")
    print("Type 'quit' or 'exit', or press Enter on an empty line to stop.")

    token_provider = get_bearer_token_provider(
        DefaultAzureCredential(), TOKEN_SCOPE
    )
    with OpenAI(api_key=token_provider, base_url=endpoint) as client:
        previous_id = None
        while (question := input("\n> ").strip()).lower() not in ("", "quit", "exit"):
            response = client.responses.create(
                model=deployment,
                input=question,
                instructions=(
                    "Use Microsoft Learn documentation to answer the user's "
                    "question and include links to the sources you used."
                ),
                tools=[
                    {
                        "type": "mcp",
                        "server_label": "microsoft_learn",
                        "server_url": "https://learn.microsoft.com/api/mcp",
                        "allowed_tools": [
                            "microsoft_docs_search",
                            "microsoft_docs_fetch",
                        ],
                        # Trust only these public, read-only documentation tools.
                        "require_approval": "never",
                    }
                ],
                tool_choice="required",
                previous_response_id=previous_id,
            )

            calls = []
            for item in response.output:
                if item.type == "mcp_list_tools" and item.error is not None:
                    sys.exit(f"MCP tool discovery failed: {item.error}")
                if item.type == "mcp_call":
                    print(f"MCP call: {item.name}({item.arguments})")
                    if item.error is not None:
                        sys.exit(f"MCP call failed: {item.error}")
                    if item.output is None:
                        sys.exit("The MCP call did not return any data.")
                    calls.append(item)

            if response.status != "completed":
                sys.exit(
                    f"Response did not complete: {response.status} "
                    f"({response.error or response.incomplete_details})"
                )
            if not calls:
                sys.exit("The model did not call the MCP server; try running again.")
            if not response.output_text:
                sys.exit("The response did not contain an answer.")

            print(f"\nAnswer:\n{response.output_text}")
            previous_id = response.id


if __name__ == "__main__":
    main()
