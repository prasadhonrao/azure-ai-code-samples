"""Create a search index and upload the Zynsys help articles to it.

Safe to run again: it updates the index and the articles.

Run: python 01-generative-ai/03-tools/05-azure-ai-search/create_index.py
"""

import json
import os
from pathlib import Path

from azure.identity import DefaultAzureCredential
from azure.search.documents import SearchClient
from azure.search.documents.indexes import SearchIndexClient
from azure.search.documents.indexes.models import (
    SearchableField,
    SearchFieldDataType,
    SearchIndex,
    SimpleField,
)
from dotenv import load_dotenv

load_dotenv()

search_endpoint = os.environ["SEARCH_ENDPOINT"]
search_index_name = os.environ["SEARCH_INDEX_NAME"]
credential = DefaultAzureCredential()

# Searchable fields are used to find articles. The agent cites the title and URL.
index = SearchIndex(
    name=search_index_name,
    fields=[
        SimpleField(name="id", type=SearchFieldDataType.String, key=True),
        SearchableField(name="title", type=SearchFieldDataType.String),
        SearchableField(name="content", type=SearchFieldDataType.String),
        SimpleField(name="url", type=SearchFieldDataType.String),
    ],
)
SearchIndexClient(search_endpoint, credential).create_or_update_index(index)

articles = json.loads(
    (Path(__file__).parent / "articles.json").read_text(encoding="utf-8")
)
results = SearchClient(search_endpoint, search_index_name, credential).upload_documents(
    articles
)
for result in results:
    print(f"{result.key}: {'uploaded' if result.succeeded else result.error_message}")
