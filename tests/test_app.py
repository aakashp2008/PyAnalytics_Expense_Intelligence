
import pytest

import db
from app import create_app


@pytest.fixture
def client(tmp_path):
    """Create a Flask test client with an isolated SQLite database."""
    database = tmp_path / "test_expenses.db"

    app = create_app({
        "TESTING": True,
        "SECRET_KEY": "test-secret",
        "DATABASE": str(database),
    })

    with app.test_client() as test_client:
        yield test_client, database


def test_dashboard_loads(client):
    test_client, _ = client

    response = test_client.get("/")

    assert response.status_code == 200
    assert b"Command Center" in response.data


def test_expenses_page_loads(client):
    test_client, _ = client

    response = test_client.get("/expenses")

    assert response.status_code == 200
    assert b"Add New Expense" in response.data


def test_add_expense_saves_to_database(client):
    test_client, database = client

    response = test_client.post(
        "/add",
        data={
            "date": "2026-12-26",
            "category": "Food",
            "description": "Lunch",
            "amount": "150",
        },
        follow_redirects=True,
    )

    records = db.get_all(str(database))

    assert response.status_code == 200
    assert len(records) == 1
    assert records[0]["description"] == "Lunch"
    assert records[0]["amount"] == 150.0


def test_invalid_expense_is_rejected(client):
    test_client, database = client

    response = test_client.post(
        "/add",
        data={
            "date": "2026-12-26",
            "category": "Food",
            "description": "Invalid expense",
            "amount": "-100",
        },
        follow_redirects=True,
    )

    records = db.get_all(str(database))

    assert response.status_code == 200
    assert len(records) == 0
    assert b"Amount" in response.data


def test_month_filter(client):
    test_client, database = client

    db.add_expense(
        "2026-12-10",
        "Food",
        "December lunch",
        150,
        str(database),
    )

    db.add_expense(
        "2026-11-10",
        "Travel",
        "November bus",
        50,
        str(database),
    )

    response = test_client.get("/expenses?month=2026-12")

    assert response.status_code == 200
    assert b"December lunch" in response.data
    assert b"November bus" not in response.data
