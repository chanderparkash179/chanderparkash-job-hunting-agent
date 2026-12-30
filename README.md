# Job-Hunting Agent

A simple Python AI agent that reads my profile, searches for remote jobs open to Pakistan on [Himalayas](https://himalayas.app), and drafts a short cover letter locally.

It does not submit anything automatically. Drafts and the application tracker are saved locally under `applications/` for manual review.

## Project Structure

- `agent.py` - Main agent loop that connects to the LLM and executes tool calls.
- `tools.py` - Tool definitions (`read_profile`, `search_jobs`, `save_application`).
- `profile.md` - My skills, projects, and target roles (no personal contact details).
- `.env.example` - Environment variable template for the API key and model.

## Setup & Run

1. Clone the repository:
   ```bash
   git clone https://github.com/chanderparkash179/chanderparkash-job-hunting-agent.git
   cd chanderparkash-job-hunting-agent
   ```

2. Create a `.env` file from `.env.example` and add your OpenRouter API key:
   ```bash
   cp .env.example .env
   ```

3. Install dependencies and run the agent with `uv`:
   ```bash
   uv sync
   uv run agent.py
   ```

   You can also pass a custom prompt:
   ```bash
   uv run agent.py "Find a remote Java Spring Boot role for me"
   ```

## Notes

- `.env` and `applications/` are listed in `.gitignore` so API keys and local drafts are never pushed to GitHub.
- Job listings are fetched from the public Himalayas API filtered for `PK`.
