"""
Tests for task API endpoints.
"""
import pytest

import main


@pytest.fixture(autouse=True)
def isolated_tasks():
    """Tasks live in a module-level list, so snapshot and restore it around each test."""
    saved = list(main.tasks)
    main.tasks.clear()
    yield
    main.tasks[:] = saved


def create(client, **overrides):
    payload = {"title": "Review Q4 stock", "priority": "high", "dueDate": "2026-12-20", **overrides}
    return client.post("/api/tasks", json=payload)


class TestTaskEndpoints:
    """Test suite for task-related endpoints."""

    def test_get_all_tasks_empty(self, client):
        """Test that the task list starts empty."""
        response = client.get("/api/tasks")
        assert response.status_code == 200
        assert response.json() == []

    def test_create_task(self, client):
        """Test creating a task returns 201 with a pending task."""
        response = create(client)
        assert response.status_code == 201

        task = response.json()
        assert task["title"] == "Review Q4 stock"
        assert task["priority"] == "high"
        assert task["dueDate"] == "2026-12-20"
        assert task["status"] == "pending"
        # String ids keep API tasks distinct from the integer-id mock tasks in the client.
        assert isinstance(task["id"], str)
        assert task["id"].startswith("task-")

    def test_create_task_defaults_priority(self, client):
        """Test that priority defaults to medium."""
        response = client.post("/api/tasks", json={"title": "No priority", "dueDate": "2026-12-20"})
        assert response.status_code == 201
        assert response.json()["priority"] == "medium"

    def test_created_tasks_listed_newest_first(self, client):
        """Test that new tasks appear first in the list."""
        first = create(client, title="First").json()
        second = create(client, title="Second").json()

        data = client.get("/api/tasks").json()
        assert [t["id"] for t in data] == [second["id"], first["id"]]

    def test_task_ids_are_unique(self, client):
        """Test that each created task gets a unique id."""
        ids = {create(client, title=f"Task {i}").json()["id"] for i in range(5)}
        assert len(ids) == 5

    @pytest.mark.parametrize("payload", [
        {"title": "", "dueDate": "2026-12-20"},
        {"title": "Bad priority", "priority": "urgent", "dueDate": "2026-12-20"},
        {"title": "Bad date", "dueDate": "not-a-date"},
        {"title": "Missing date"},
    ])
    def test_create_task_invalid_input(self, client, payload):
        """Test that invalid task input is rejected."""
        response = client.post("/api/tasks", json=payload)
        assert response.status_code == 422

    def test_toggle_task(self, client):
        """Test toggling a task to completed and back to pending."""
        task_id = create(client).json()["id"]

        response = client.patch(f"/api/tasks/{task_id}")
        assert response.status_code == 200
        assert response.json()["status"] == "completed"

        response = client.patch(f"/api/tasks/{task_id}")
        assert response.status_code == 200
        assert response.json()["status"] == "pending"

    def test_delete_task(self, client):
        """Test deleting a task removes it from the list."""
        task_id = create(client).json()["id"]

        response = client.delete(f"/api/tasks/{task_id}")
        assert response.status_code == 200
        assert response.json()["id"] == task_id

        assert client.get("/api/tasks").json() == []

    @pytest.mark.parametrize("method", ["patch", "delete"])
    def test_nonexistent_task(self, client, method):
        """Test that toggling or deleting an unknown task returns 404."""
        response = getattr(client, method)("/api/tasks/task-999")
        assert response.status_code == 404

        data = response.json()
        assert "detail" in data
        assert "not found" in data["detail"].lower()
