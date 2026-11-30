
import requests


class TicketForgeAPI:
    """Client for communicating with the TicketForge API."""

    def __init__(self, config):
        self.base_url = config["base_url"].rstrip("/")
        self.session = requests.Session()

        # HTTP Basic Authentication
        self.session.auth = (
            config["username"],
            config["password"]
        )

        self.session.headers.update({
            "Content-Type": "application/json",
            "Accept": "application/json"
        })

    def _request(self, method, endpoint, **kwargs):
        """Send an HTTP request and handle errors."""

        url = f"{self.base_url}/api/tforge/{endpoint}"

        try:
            response = self.session.request(
                method,
                url,
                timeout=15,
                **kwargs
            )

            response.raise_for_status()
            return response.json()

        except requests.exceptions.HTTPError:
            message = response.text[:500]
            raise RuntimeError(
                f"API Error ({response.status_code}): {message}"
            )

        except requests.exceptions.RequestException as error:
            raise RuntimeError(f"Connection error: {error}")

    def create_ticket(self, title, description, depends_on=None):
        """Create a new ticket."""

        payload = {
            "title": title,
            "description": description,
            "dependsOn": depends_on
        }

        return self._request(
            "POST",
            "workitem/publish",
            json=payload
        )

    def list_tickets(self, limit=5):
        """Get the current user's tickets."""

        return self._request(
            "GET",
            "workitems/mine",
            params={"limit": limit}
        )

    def update_ticket(
        self,
        ref,
        title,
        description,
        stage="open",
        depends_on=None,
        custom_fields=None
    ):
        """Update an existing ticket."""

        payload = {
            "title": title,
            "description": description,
            "stage": stage,
            "dependsOn": depends_on,
            "customFields": custom_fields or {}
        }

        return self._request(
            "PUT",
            f"workitem/{ref}",
            json=payload
        )
