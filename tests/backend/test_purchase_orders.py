"""
Tests for purchase order API endpoints and their effect on the backlog.
"""
import pytest

import main


@pytest.fixture(autouse=True)
def isolated_purchase_orders():
    """POs are appended to a shared in-memory list, so snapshot and restore it around each test."""
    saved = list(main.purchase_orders)
    main.purchase_orders.clear()
    yield
    main.purchase_orders[:] = saved


@pytest.fixture
def backlog_item(client):
    """A real backlog item to raise a PO against."""
    items = client.get("/api/backlog").json()
    assert len(items) > 0
    return items[0]


def po_payload(backlog_item_id, **overrides):
    return {
        "backlog_item_id": backlog_item_id,
        "supplier_name": "Acme Parts",
        "quantity": 350,
        "unit_cost": 12.5,
        "expected_delivery_date": "2026-12-30",
        "notes": "Expedite",
        **overrides,
    }


class TestPurchaseOrderEndpoints:
    """Test suite for purchase-order-related endpoints."""

    def test_create_purchase_order(self, client, backlog_item):
        """Test creating a purchase order returns 201 with the stored PO."""
        response = client.post("/api/purchase-orders", json=po_payload(backlog_item["id"]))
        assert response.status_code == 201

        po = response.json()
        assert po["id"].startswith("PO-")
        assert po["backlog_item_id"] == backlog_item["id"]
        assert po["supplier_name"] == "Acme Parts"
        assert po["quantity"] == 350
        assert abs(po["unit_cost"] - 12.5) < 0.01
        assert po["expected_delivery_date"] == "2026-12-30"
        assert po["status"] == "pending"
        assert "T" in po["created_date"]
        assert po["notes"] == "Expedite"

    def test_backlog_reflects_purchase_order(self, client, backlog_item):
        """Test that the backlog returns the PO for the item it was raised against."""
        po = client.post("/api/purchase-orders", json=po_payload(backlog_item["id"])).json()

        items = {i["id"]: i for i in client.get("/api/backlog").json()}
        updated = items[backlog_item["id"]]
        assert updated["has_purchase_order"] is True
        assert updated["purchase_order_id"] == po["id"]
        assert updated["purchase_order"] == po

        # Other items are untouched.
        for item_id, item in items.items():
            if item_id != backlog_item["id"]:
                assert item["has_purchase_order"] is False
                assert item["purchase_order_id"] is None
                assert item["purchase_order"] is None

    def test_backlog_without_purchase_orders(self, client):
        """Test that backlog items carry empty PO fields when none exist."""
        for item in client.get("/api/backlog").json():
            assert item["has_purchase_order"] is False
            assert item["purchase_order_id"] is None
            assert item["purchase_order"] is None

    def test_duplicate_purchase_order_rejected(self, client, backlog_item):
        """Test that a second PO for the same backlog item returns 409."""
        assert client.post("/api/purchase-orders", json=po_payload(backlog_item["id"])).status_code == 201

        response = client.post("/api/purchase-orders", json=po_payload(backlog_item["id"]))
        assert response.status_code == 409
        assert "already has" in response.json()["detail"].lower()

    def test_purchase_order_nonexistent_backlog_item(self, client):
        """Test that a PO for an unknown backlog item returns 404."""
        response = client.post("/api/purchase-orders", json=po_payload("nonexistent-999"))
        assert response.status_code == 404

        data = response.json()
        assert "detail" in data
        assert "not found" in data["detail"].lower()

    @pytest.mark.parametrize("overrides", [
        {"supplier_name": ""},
        {"quantity": 0},
        {"quantity": -5},
        {"unit_cost": 0},
        {"expected_delivery_date": "next week"},
    ])
    def test_create_purchase_order_invalid_input(self, client, backlog_item, overrides):
        """Test that invalid PO input is rejected and nothing is stored."""
        response = client.post("/api/purchase-orders", json=po_payload(backlog_item["id"], **overrides))
        assert response.status_code == 422
        assert main.purchase_orders == []
