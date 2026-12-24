# RAG MCP Server

## Overview

This project is a RAG MCP server for retrieving information from documents. You can
download this repository and customize it to search internal company documents,
company policies, legal texts, or other knowledge sources.

The server uses PostgreSQL with pgvector, an embedding model, and the Model Context
Protocol (MCP) to provide document search and retrieval tools to an LLM.

## Prerequisites

- Python 3.10 or later
- PostgreSQL
- Git
- An internet connection for downloading the embedding model and Python packages

## Installation and Setup

Follow these steps in order.

### 1. Install PostgreSQL

Install PostgreSQL on your system and make sure the PostgreSQL server is running.

### 2. Install pgvector

Install the pgvector extension for PostgreSQL by following:

- [pgvector installation guide](instructions/install_pgvector.md)

### 3. Prepare your documents

Review the document requirements in:

- [Master document policy rules](instructions/document_policy.md)

Each policy document must include the required YAML metadata and follow the
single-source-of-truth and anti-overlap rules.

### 4. Add documents to the active folder

Place documents in [`policies/active/`](policies/active/). You can organize them by
department or project, for example:

```text
policies/
└── active/
    ├── hr/
    ├── finance/
    ├── it/
    └── customer_service/
```

Expired or replaced documents should be moved to
[`policies/archive/`](policies/archive/) instead of being deleted.

### 5. Create the environment file

Copy `.env.example` to `.env`:

```bash
cp .env.example .env
```

On Windows Command Prompt, use:

```cmd
copy .env.example .env
```

Update `.env` with your PostgreSQL connection details, database credentials, model
configuration, and MCP server settings. Do not commit `.env` to Git.

### 6. Create the database and database users

Connect to PostgreSQL and run the SQL scripts in
[`sql/00__manual/`](sql/00__manual/) in the following order:

1. `01_init_db.sql`
2. `02_create_flyway_user.sql`
3. `03__create_users.sql`
4. `04__create_vector_extension.sql`

Before running the scripts, replace the placeholder values such as
`<<FLYWAY_USERNAME>>`, `<<FLYWAY_PASSWORD>>`, `<<INGESTION_USERNAME>>`,
`<<INGESTION_PASSWORD>>`, `<<MCP_USERNAME>>`, and `<<MCP_PASSWORD>>` with the
values configured in `.env`.

Run the scripts against the appropriate PostgreSQL database:

- Run `01_init_db.sql` to create the `rag_db` database.
- Run `02_create_flyway_user.sql`, `03__create_users.sql`, and
  `04__create_vector_extension.sql` against `rag_db`.

### 7. Create a virtual environment

From the project root, create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Linux or macOS:

```bash
source .venv/bin/activate
```

Activate it on Windows Command Prompt:

```cmd
.venv\Scripts\activate.bat
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 8. Install dependencies

Install the required Python packages:

```bash
pip install -r requirements.txt
```

### 9. Run database migrations

Run the schema migration script:

```bash
python migrate_schema.py
```

### 10. Download the embedding model

Download the configured embedding model:

```bash
python download_model.py
```

The model is stored in the directory configured by `MODEL_PATH`.

### 11. Ingest documents

Process the documents in `POLICIES_DIR`, create embeddings, and store them in
PostgreSQL:

```bash
python embedding.py
```

### 12. Start the MCP server

Start the MCP server:

```bash
python mcp_server.py
```

The server uses the `MCP_HOST`, `MCP_PORT`, and `MCP_STREAMABLE_HTTP_PATH`
values from `.env`.

## Connect the MCP Server to an LLM

After the MCP server is running, connect it to your LLM client.

### Add a System Prompt or Skill

The MCP server provides tools, but the LLM also needs instructions that tell it
when and how to use those tools. Use the prompt in
[`skills/answer__skill.md`](skills/answer__skill.md) as the system prompt or
skill instructions for your LLM.

For Gemini, create a new Gemini Skill (or Gem) and add this prompt

In Gemini, configure the Skill or Gem to use the MCP server connection, then
select the Skill when starting a conversation. The exact UI for creating a Skill,
Gem, or MCP connection can vary by Gemini product and account.

For other LLM clients, add the same prompt to the client's system prompt,
instructions, custom instructions, or agent configuration area.

### External Access

Use a tunneling service such as Cloudflare Tunnel or ngrok when the LLM needs to
reach the MCP server from outside your local network. Remember to add value of MCP_STREAMABLE_HTTP_PATH in .env file to connect with MCP server, pattern: `<your-domain>MCP_STREAMABLE_HTTP_PATH`. For example: `https://mcp.server.vn/secret-62936v25/mcp`

- For a quick demonstration, use a Cloudflare Quick Tunnel.
- For a stable external URL, use a Cloudflare Named Tunnel.
- A Gemini web bot can connect to the MCP server through a Named Tunnel.

### Internal Access

For internal use, configure your LLM client with a JSON configuration that points
to the local MCP server address and streamable HTTP path.

## Project Structure

```text
.
├── instructions/
│   ├── install_pgvector.md
│   └── document_policy.md
├── scripts/
├── skills/
├── model/
├── policies/
│   ├── active/
│   └── archive/
├── sql/
│   └── 00__manual/
│   └── 01__versions/
│   └── 02__repeatable/
├── embedding.py
├── download_model.py
├── migrate_schema.py
├── mcp_server.py
├── .env
└── requirements.txt
```

## Support

For questions or support, contact:

- Email: [phanhuyhoang0203@gmail.com](mailto:phanhuyhoang0203@gmail.com)
