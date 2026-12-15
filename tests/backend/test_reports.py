"""
Tests for report API endpoints.
"""
import pytest


QUARTERLY = "/api/reports/quarterly"
MONTHLY = "/api/reports/monthly-trends"


class TestQuarterlyReportEndpoints:
    """Test suite for /api/reports/quarterly."""

    def test_get_quarterly_reports(self, client):
        """Test getting all quarterly reports."""
        response = client.get(QUARTERLY)
        assert response.status_code == 200

        data = response.json()
        assert [q["quarter"] for q in data] == ["Q1-2025", "Q2-2025", "Q3-2025", "Q4-2025"]
        for q in data:
            for field in ("total_orders", "total_revenue", "delivered_orders",
                          "avg_order_value", "fulfillment_rate"):
                assert field in q

    def test_quarterly_totals_match_orders(self, client):
        """Test that quarterly totals add up to the order list."""
        all_orders = client.get("/api/orders").json()
        data = client.get(QUARTERLY).json()

        assert sum(q["total_orders"] for q in data) == len(all_orders)
        assert abs(sum(q["total_revenue"] for q in data)
                   - sum(o["total_value"] for o in all_orders)) < 0.05

    def test_quarterly_calculations(self, client):
        """Test average order value and fulfillment rate per quarter."""
        for q in client.get(QUARTERLY).json():
            assert abs(q["avg_order_value"] - q["total_revenue"] / q["total_orders"]) < 0.01
            expected_rate = q["delivered_orders"] / q["total_orders"] * 100
            assert abs(q["fulfillment_rate"] - expected_rate) < 0.06

    def test_quarterly_revenue_is_rounded(self, client):
        """Test that revenue has no float noise beyond 2 decimals."""
        for q in client.get(QUARTERLY).json():
            assert round(q["total_revenue"], 2) == q["total_revenue"]

    def test_get_quarterly_by_warehouse(self, client):
        """Test that the warehouse filter matches the filtered order list."""
        orders = client.get("/api/orders?warehouse=Tokyo").json()
        data = client.get(f"{QUARTERLY}?warehouse=Tokyo").json()
        assert sum(q["total_orders"] for q in data) == len(orders)

    def test_get_quarterly_by_status(self, client):
        """Test that filtering to Delivered gives a 100% fulfillment rate."""
        data = client.get(f"{QUARTERLY}?status=Delivered").json()
        assert len(data) > 0
        for q in data:
            assert q["fulfillment_rate"] == 100.0

    def test_get_quarterly_by_month(self, client):
        """Test that a month filter restricts results to that month's quarter."""
        data = client.get(f"{QUARTERLY}?month=2025-05").json()
        assert [q["quarter"] for q in data] == ["Q2-2025"]

        orders = client.get("/api/orders?month=2025-05").json()
        assert data[0]["total_orders"] == len(orders)

    def test_get_quarterly_multiple_filters(self, client):
        """Test combined filters match the equivalent order query."""
        query = "warehouse=London&category=Sensors&status=Shipped&month=Q3-2025"
        orders = client.get(f"/api/orders?{query}").json()
        data = client.get(f"{QUARTERLY}?{query}").json()
        assert sum(q["total_orders"] for q in data) == len(orders)

    def test_quarterly_no_matches(self, client):
        """Test that a filter with no matching orders returns an empty list."""
        response = client.get(f"{QUARTERLY}?warehouse=Nowhere")
        assert response.status_code == 200
        assert response.json() == []


class TestMonthlyTrendEndpoints:
    """Test suite for /api/reports/monthly-trends."""

    def test_get_monthly_trends(self, client):
        """Test getting monthly trends, sorted by month."""
        response = client.get(MONTHLY)
        assert response.status_code == 200

        data = response.json()
        months = [m["month"] for m in data]
        assert months == sorted(months)
        assert len(months) == 12
        for m in data:
            assert m["delivered_count"] <= m["order_count"]

    def test_monthly_totals_match_quarterly(self, client):
        """Test that monthly totals agree with quarterly totals."""
        monthly = client.get(MONTHLY).json()
        quarterly = client.get(QUARTERLY).json()

        assert sum(m["order_count"] for m in monthly) == sum(q["total_orders"] for q in quarterly)
        assert abs(sum(m["revenue"] for m in monthly)
                   - sum(q["total_revenue"] for q in quarterly)) < 0.05

    def test_monthly_revenue_is_rounded(self, client):
        """Test that revenue has no float noise beyond 2 decimals."""
        for m in client.get(MONTHLY).json():
            assert round(m["revenue"], 2) == m["revenue"]

    def test_get_monthly_by_month(self, client):
        """Test that a single-month filter returns just that month."""
        data = client.get(f"{MONTHLY}?month=2025-03").json()
        assert [m["month"] for m in data] == ["2025-03"]

    def test_get_monthly_by_quarter(self, client):
        """Test that a quarter filter returns its three months."""
        data = client.get(f"{MONTHLY}?month=Q4-2025").json()
        assert [m["month"] for m in data] == ["2025-10", "2025-11", "2025-12"]

    @pytest.mark.parametrize("query", [
        "warehouse=San Francisco",
        "category=Actuators",
        "status=Backordered",
    ])
    def test_get_monthly_by_filter(self, client, query):
        """Test that each filter matches the equivalent order query."""
        orders = client.get(f"/api/orders?{query}").json()
        data = client.get(f"{MONTHLY}?{query}").json()
        assert sum(m["order_count"] for m in data) == len(orders)
        assert abs(sum(m["revenue"] for m in data) - sum(o["total_value"] for o in orders)) < 0.05

    def test_monthly_all_is_unfiltered(self, client):
        """Test that 'all' values behave like no filter."""
        unfiltered = client.get(MONTHLY).json()
        data = client.get(f"{MONTHLY}?warehouse=all&category=all&status=all&month=all").json()
        assert data == unfiltered
