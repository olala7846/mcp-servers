from fastmcp import FastMCP
from jules_client import JulesClient
import os

# Initialize FastMCP server
mcp = FastMCP("google-jules")

@mcp.tool()
async def delegate_task(task: str) -> str:
    """delegate a simple task to Jules, return a session ID"""
    try:
        client = JulesClient()
        session = await client.create_session(task)
        # Google APIs usually return 'name' as the unique identifier/resource path
        session_name = session.get("name")
        return f"Task delegated successfully. Session ID: {session_name}\nResponse: {session}"
    except Exception as e:
        return f"Error delegating task: {str(e)}"

@mcp.tool()
async def get_session_status(session_id: str) -> str:
    """fetch session status and get progress / activities"""
    try:
        client = JulesClient()
        session = await client.get_session(session_id)
        activities = await client.list_activities(session_id)
        
        status = session.get("state", "UNKNOWN")
        
        activity_lines = []
        for activity in activities:
            a_type = activity.get("type", "Unknown Function")
            a_desc = activity.get("description", "No description")
            activity_lines.append(f"- [{a_type}] {a_desc}")
            
        activities_str = "\n".join(activity_lines) if activity_lines else "No activities found."
        
        return f"Session: {session_id}\nStatus: {status}\nActivities:\n{activities_str}"
    except Exception as e:
        return f"Error getting session status: {str(e)}"

@mcp.tool()
async def reply_to_session(session_id: str, message: str) -> str:
    """being able to reply to the session to interact/unblock the next move"""
    try:
        client = JulesClient()
        # Ensure session_id is valid
        if not session_id:
            return "Error: Session ID is required."
            
        resp = await client.reply(session_id, message)
        return f"Reply sent. Response: {resp}"
    except Exception as e:
        return f"Error replying to session: {str(e)}"

if __name__ == "__main__":
    mcp.run()
