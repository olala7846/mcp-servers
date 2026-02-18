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

Or run it directly with Python:

```bash
python server.py
```

### Tools

- **delegate_task(task: str)**: Delegates a coding task to Jules. Returns a session ID.
- **get_session_status(session_id: str)**: Gets the status and recent activities of a Jules session.
- **reply_to_session(session_id: str, message: str)**: Replies to a Jules session with a user message.

## API Notes

This server uses the Google Jules API. The current implementation assumes standard endpoints. If you are using a specific Google Cloud Project, you may need to adjust the `JulesClient` to support `projects/{project}/locations/{location}/sessions` resource names.