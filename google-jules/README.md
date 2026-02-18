# Google Jules MCP Server

A Model Context Protocol (MCP) server that wraps the Google Jules API, allowing agents to delegate coding tasks to Jules.

## Prerequisites

- Python 3.10+
- `fastmcp`
- `httpx`
- A valid Google Jules API Key (`GOOGLE_JULES_API_KEY`)

## Installation

1. Clone this repository.
2. Install dependencies:
   ```bash
   pip install fastmcp httpx pydantic
   ```

## Configuration

Set the `GOOGLE_JULES_API_KEY` environment variable:

```bash
export GOOGLE_JULES_API_KEY="your_api_key_here"
```

## Usage

### Running the Server

You can run the server using `fastmcp`:

```bash
fastmcp dev server.py
```

### User Journey

1.  **List Sources**: Identify available code repositories that Jules can access.
    ```
    list_sources()
    ```
2.  **Delegate Task**: Start a new coding session. You can specify a source and branch if needed.
    ```
    delegate_task(task="Fix the login bug", source="sources/github-myorg-myrepo", branch="main")
    ```
3.  **Check Status**: Monitor the progress of a session.
    ```
    get_session_status(session_id="projects/.../sessions/...")
    ```
4.  **Reply/Interact**: Provide feedback or answer questions from Jules.
    ```
    reply_to_session(session_id="projects/.../sessions/...", message="Use JWT for authentication")
    ```
5.  **List Sessions**: View all active or past sessions.
    ```
    list_sessions()
    ```

### Tools

- **list_sources()**: Lists available code sources.
- **delegate_task(task: str, source: str = None, branch: str = None)**: Delegates a coding task to Jules. Returns a session ID.
- **get_session_status(session_id: str)**: Gets the status and recent activities of a Jules session.
- **reply_to_session(session_id: str, message: str)**: Replies to a Jules session with a user message.
- **list_sessions()**: Lists existing Jules sessions.

## API Notes

This server uses the Google Jules API. The current implementation assumes standard endpoints. If you are using a specific Google Cloud Project, you may need to adjust the `JulesClient` to support `projects/{project}/locations/{location}/sessions` resource names.