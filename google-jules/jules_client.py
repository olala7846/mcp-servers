import os
import httpx
from typing import List, Dict, Any, Optional

class JulesClient:
    """Client for interacting with the Google Jules API."""
    
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.environ.get("GOOGLE_JULES_API_KEY")
        if not self.api_key:
            raise ValueError("GOOGLE_JULES_API_KEY environment variable is required")
        
        self.base_url = "https://jules.googleapis.com"
        self.headers = {
            "X-Goog-Api-Key": self.api_key,
            "Content-Type": "application/json"
        }

    async def _post(self, path: str, json: Dict[str, Any]) -> Dict[str, Any]:
        url = f"{self.base_url}{path}"
        async with httpx.AsyncClient() as client:
            try:
                resp = await client.post(url, json=json, headers=self.headers)
                resp.raise_for_status()
                return resp.json()
            except httpx.HTTPStatusError as e:
                # Add more context to error if possible
                raise RuntimeError(f"API request failed: {e.response.text}") from e
            except Exception as e:
                raise RuntimeError(f"Request failed: {str(e)}") from e

    async def _get(self, path: str) -> Dict[str, Any]:
        url = f"{self.base_url}{path}"
        async with httpx.AsyncClient() as client:
            try:
                resp = await client.get(url, headers=self.headers)
                resp.raise_for_status()
                return resp.json()
            except httpx.HTTPStatusError as e:
                raise RuntimeError(f"API request failed: {e.response.text}") from e
            except Exception as e:
                raise RuntimeError(f"Request failed: {str(e)}") from e

    async def create_session(
        self, 
        task: str, 
        source: Optional[str] = None, 
        branch: Optional[str] = None
    ) -> Dict[str, Any]:
        """Creates a new coding session with Jules."""
        payload = {"prompt": task}
        
        if source:
            source_context = {"source": source}
            if branch:
                source_context["githubRepoContext"] = {"startingBranch": branch}
            payload["sourceContext"] = source_context
            
        return await self._post("/v1alpha/sessions", payload)

    async def list_sources(self) -> List[Dict[str, Any]]:
        """Lists available code sources."""
        resp = await self._get("/v1alpha/sources")
        return resp.get("sources", [])

    async def list_sessions(self) -> List[Dict[str, Any]]:
        """Lists existing sessions."""
        # Note: Pagination might be needed for a robust implementation, 
        # but starting simple as per instructions.
        resp = await self._get("/v1alpha/sessions")
        return resp.get("sessions", [])

    async def get_session(self, session_id: str) -> Dict[str, Any]:
        """Retrieves session details."""
        # session_id should be the full resource name (e.g. projects/.../sessions/...)
        # If purely an ID is passed, we might need to prepend path.
        # We assume the API returns the full name in 'name' field which is what we use as ID.
        if not session_id.startswith("/") and "sessions/" not in session_id:
             # Heuristic check
             pass
        
        # Ensure leading slash if needed or just path
        path = f"/v1alpha/{session_id}" if not session_id.startswith("v1alpha") and not session_id.startswith("/") else f"/{session_id}"
        # If session_id starts with projects/, ensure it's prefixed with /v1alpha/ if not present
        if session_id.startswith("projects/") and "/v1alpha/" not in path:
             path = f"/v1alpha/{session_id}"
             
        return await self._get(path)

    async def list_activities(self, session_id: str) -> List[Dict[str, Any]]:
        """Lists activities for a session."""
        path = f"/v1alpha/{session_id}" if not session_id.startswith("v1alpha") and not session_id.startswith("/") else f"/{session_id}"
        if session_id.startswith("projects/") and "/v1alpha/" not in path:
             path = f"/v1alpha/{session_id}"

        resp = await self._get(f"{path}/activities")
        return resp.get("activities", [])

    async def reply(self, session_id: str, message: str) -> Dict[str, Any]:
        """Replies to the session."""
        path = f"/v1alpha/{session_id}" if not session_id.startswith("v1alpha") and not session_id.startswith("/") else f"/{session_id}"
        if session_id.startswith("projects/") and "/v1alpha/" not in path:
             path = f"/v1alpha/{session_id}"

        return await self._post(f"{path}:reply", {"message": message})
