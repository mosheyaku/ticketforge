from unittest.mock import Mock

from api import TicketForgeAPI
import pytest
import requests


def create_api():
    config = {
        "base_url": "https://example.com",
        "username": "test_user",
        "password": "test_password",
    }
    return TicketForgeAPI(config)


def test_create_ticket():
    api = create_api()

    response = Mock()
    response.json.return_value = {
        "workitem": {"ref": "TF-123", "title": "Test Ticket", "stage": "open"}
    }

    api.session.request = Mock(return_value=response)

    result = api.create_ticket(
        title="Test Ticket", description="Testing API", depends_on=["TF-100"]
    )

    assert result["workitem"]["ref"] == "TF-123"

    api.session.request.assert_called_once_with(
        "POST",
        "https://example.com/api/tforge/workitem/publish",
        timeout=15,
        json={
            "title": "Test Ticket",
            "description": "Testing API",
            "dependsOn": ["TF-100"],
        },
    )


def test_list_tickets():
    api = create_api()

    response = Mock()
    response.json.return_value = {
        "workitems": [{"ref": "TF-123", "title": "Test Ticket", "stage": "open"}],
        "pagination": {"limit": 5, "hasMore": False},
    }

    api.session.request = Mock(return_value=response)

    result = api.list_tickets(limit=5)

    assert len(result["workitems"]) == 1
    assert result["workitems"][0]["ref"] == "TF-123"

    api.session.request.assert_called_once_with(
        "GET",
        "https://example.com/api/tforge/workitems/mine",
        timeout=15,
        params={"limit": 5},
    )


def test_update_ticket():
    api = create_api()

    response = Mock()
    response.json.return_value = {
        "workitem": {"ref": "TF-123", "title": "Updated Ticket", "stage": "review"}
    }

    api.session.request = Mock(return_value=response)

    result = api.update_ticket(
        ref="TF-123",
        title="Updated Ticket",
        description="Updated description",
        stage="review",
    )

    assert result["workitem"]["stage"] == "review"

    api.session.request.assert_called_once_with(
        "PUT",
        "https://example.com/api/tforge/workitem/TF-123",
        timeout=15,
        json={
            "title": "Updated Ticket",
            "description": "Updated description",
            "stage": "review",
            "dependsOn": None,
            "customFields": {},
        },
    )


def test_api_http_error():
    api = create_api()

    response = Mock()
    response.status_code = 400
    response.text = "Bad Request"
    response.raise_for_status.side_effect = requests.exceptions.HTTPError()

    api.session.request = Mock(return_value=response)

    with pytest.raises(RuntimeError, match="API Error"):
        api.list_tickets()


def test_api_connection_error():
    api = create_api()

    api.session.request = Mock(
        side_effect=requests.exceptions.ConnectionError("Network unavailable")
    )

    with pytest.raises(RuntimeError, match="Connection error"):
        api.list_tickets()
