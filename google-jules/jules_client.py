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

    async def create_session(self, task: str) -> Dict[str, Any]:
        """Creates a new coding session with Jules."""
        # Note: The endpoint and payload structure are based on standard Google API patterns.
        # Verify if /v1alpha/sessions is correct or if project/location prefix is needed.
        # If the API follows resource-oriented design, it might be:
        # POST /v1alpha/projects/{project}/locations/{location}/sessions
        # But without project ID, checking if global endpoint exists or defaults.
        # For now, using a placeholder project structure which user might need to configure
        # if the global endpoint isn't available.
        
        # However, for simplicity and lacking project ID, trying the most direct path.
        # If this fails, we need to update to accept PROJECT_ID.
        
        return await self._post("/v1alpha/sessions", {"prompt": task})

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
