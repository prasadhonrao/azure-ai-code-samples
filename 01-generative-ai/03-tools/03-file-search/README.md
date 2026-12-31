# File search

Answer questions from your own documents. The scripts upload the files in
[policies](policies) to a vector store, and the model searches it for answers.

## Scripts

| Script                                       | Calls    | What it shows                     |
| -------------------------------------------- | -------- | --------------------------------- |
| [file_search_model.py](file_search_model.py) | A model  | Sends the tool with each request. |
| [file_search_agent.py](file_search_agent.py) | An agent | Saves the tool in an agent.       |

## Set up

From this folder, run:

```
pip install -r requirements.txt
cp .env.example .env
```

Then set the values in `.env` for the script you want to run:

| Script                 | Variable                | Value                                                                  |
| ---------------------- | ----------------------- | ---------------------------------------------------------------------- |
| `file_search_agent.py` | `PROJECT_ENDPOINT`      | `https://<resource>.services.ai.azure.com/api/projects/<project-name>` |
| `file_search_model.py` | `AZURE_OPENAI_ENDPOINT` | `https://<resource>.openai.azure.com/openai/v1/`                       |
| `file_search_model.py` | `API_KEY`               | Optional. Without it, the script uses Entra ID.                        |
| Both                   | `MODEL_DEPLOYMENT_NAME` | Your deployment name, not the model name.                              |
| `file_search_agent.py` | `FOUNDRY_AGENT_NAME`    | A name for the agent it creates.                                       |

Run `az login`, unless you only run `file_search_model.py` with an API key. See the
[main README](../../../README.md#prerequisites) for prerequisites and roles.

## Run

Run either script:

```
python file_search_model.py
python file_search_agent.py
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
  store and uploaded files, and `file_search_agent.py` also deletes the agent version it
  created.
- Agents don't accept API keys, so `file_search_agent.py` always uses Entra ID.
