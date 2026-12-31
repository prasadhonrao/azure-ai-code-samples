"""The tools the MCP server offers. Each one matches an example in 03-tools."""

import json
import re
from pathlib import Path
from urllib.request import Request, urlopen

ARTICLES = json.loads(
    (Path(__file__).parent / "articles.json").read_text(encoding="utf-8")
)
LIFECYCLE_URL = "https://endoflife.date/api/v1/products"
PRODUCTS = [
    "windows",
    "windows-server",
    "office",
    "mssqlserver",
    "macos",
    "ubuntu",
    "python",
    "nodejs",
]


# Like 03-tools/04-function-calling.
def get_ticket_status(ticket_id: str) -> str:
    tickets = {
        "INC-1001": "in progress, assigned to the network team",
        "INC-1002": "resolved, waiting for you to confirm",
    }
    return tickets.get(ticket_id, "ticket not found")


# Like 03-tools/05-azure-ai-search, but with a simple word match.
def search_help_articles(query: str) -> str:
    words = {word for word in re.findall(r"\w+", query.lower()) if len(word) > 2}

    def score(article: dict) -> int:
        text = f"{article['title']} {article['content']}".lower()
        return len(words & set(re.findall(r"\w+", text)))

    matches = sorted(filter(score, ARTICLES), key=score, reverse=True)[:2]
    return json.dumps(matches) if matches else "no articles found"


# Like 03-tools/06-openapi.
def get_product_lifecycle(product: str) -> str:
    api_request = Request(
        f"{LIFECYCLE_URL}/{product}", headers={"User-Agent": "zynsys-sample"}
    )
    with urlopen(api_request, timeout=10) as response:
        releases = json.load(response)["result"]["releases"]
    return json.dumps(
        [
            {
                "version": release["label"],
                "security_support_ends": release["eolFrom"],
                "extended_support_ends": release.get("eoesFrom"),
            }
            for release in releases
        ]
    )


FUNCTIONS = {
    "get_ticket_status": get_ticket_status,
    "search_help_articles": search_help_articles,
    "get_product_lifecycle": get_product_lifecycle,
}


def describe(name: str, description: str, parameter: str, schema: dict) -> dict:
    return {
        "name": name,
        "description": description,
        "inputSchema": {
            "type": "object",
            "properties": {parameter: schema},
            "required": [parameter],
            "additionalProperties": False,
        },
    }


# What a client sees when it asks the server for its tools.
TOOLS = [
    describe(
        "get_ticket_status",
        "Look up the status of a support ticket by its ticket ID.",
        "ticket_id",
        {"type": "string", "description": "A ticket ID, for example INC-1001."},
    ),
    describe(
        "search_help_articles",
        "Search the Zynsys help articles for how-to steps. Cite the article's URL.",
        "query",
        {"type": "string", "description": "Keywords, for example VPN disconnects."},
    ),
    describe(
        "get_product_lifecycle",
        "Look up when each version of a software product stops being supported.",
        "product",
        {"type": "string", "enum": PRODUCTS, "description": "A product ID."},
    ),
]
