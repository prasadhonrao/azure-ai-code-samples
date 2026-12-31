# File search

Answer questions from your own documents. The scripts upload the files in
[policies](policies) to a vector store, and the model searches it for answers.

## Scripts

| Script                                                               | What it shows                     |
| -------------------------------------------------------------------- | --------------------------------- |
| [openai_sdk/file_search.py](openai_sdk/file_search.py)               | Sends the tool with each request. |
| [foundry_sdk/file_search_agent.py](foundry_sdk/file_search_agent.py) | Saves the tool in an agent.       |

## Set up

Each SDK folder has its own dependencies and settings, so you only set up the one you
want. Go to `openai_sdk` or `foundry_sdk`, then run:

```
pip install -r requirements.txt
cp .env.example .env
```

Then set these values in `.env`:

| Folder        | Variable                | Value                                                                  |
| ------------- | ----------------------- | ---------------------------------------------------------------------- |
| Both          | `MODEL_DEPLOYMENT_NAME` | Your deployment name, not the model name.                              |
| `openai_sdk`  | `AZURE_OPENAI_ENDPOINT` | `https://<resource>.openai.azure.com/openai/v1/`                       |
| `openai_sdk`  | `API_KEY`               | Optional. Without it, the script uses Entra ID.                        |
| `foundry_sdk` | `PROJECT_ENDPOINT`      | `https://<resource>.services.ai.azure.com/api/projects/<project-name>` |
| `foundry_sdk` | `FOUNDRY_AGENT_NAME`    | A name for the agent it creates.                                       |

Run `az login` unless you use an API key. See the
[main README](../../README.md#prerequisites) for prerequisites and roles.

## Run

From the SDK folder you set up, run its script:

```
python file_search.py        # in openai_sdk
python file_search_agent.py  # in foundry_sdk
```

The script lists each file as it's loaded, with a status of `completed` if it can be
searched. Then try a question for each file type:

| File                                                                        | Type       | Try                                                        | Answer        |
| --------------------------------------------------------------------------- | ---------- | ---------------------------------------------------------- | ------------- |
| [zynsys_device_return_policy.txt](policies/zynsys_device_return_policy.txt) | Plain text | _How long do I have to return a Zynsys ProBook X2 laptop?_ | 30 days       |
| [zynsys_remote_work_policy.pdf](policies/zynsys_remote_work_policy.pdf)     | PDF        | _How many days a week can I work remotely?_                | Up to 3       |
| [zynsys_security_policy.docx](policies/zynsys_security_policy.docx)         | Word       | _How quickly must I report a lost laptop?_                 | Within 1 hour |
| [zynsys_support_sla.md](policies/zynsys_support_sla.md)                     | Markdown   | _What is the first response time for a severity 1 issue?_  | 15 minutes    |

Zynsys is a fictional company. Type `exit` to quit.

## Use your own documents

Add files to the `policies` folder. Every file in it is uploaded to Azure each time
you run a script, so keep anything else out of it. Close documents in Word first,
because Word keeps a hidden temporary file next to an open document.

File search also supports PowerPoint (`.pptx`), HTML, JSON and common code files, but
not Excel or CSV. See the
[supported file types](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search#supported-file-types).

## Good to know

- File search is billed in addition to token usage.
- Type `exit` rather than closing the terminal. The scripts then delete the vector
  store and uploaded files, and the `foundry_sdk` script also deletes the agent
  version it created.
- Agents don't accept API keys, so the `foundry_sdk` script always uses Entra ID.
