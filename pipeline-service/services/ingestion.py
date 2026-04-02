import os
from datetime import date, datetime
from decimal import Decimal

import httpx
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.orm import Session

from models.customer import Customer

MOCK_SERVER_URL = os.getenv("MOCK_SERVER_URL", "http://localhost:5000")


def fetch_all_customers() -> list[dict]:
    """Fetch all customers from the Flask mock server, handling pagination."""
    all_customers = []
    page = 1
    limit = 50

    with httpx.Client(timeout=30) as client:
        while True:
            resp = client.get(
                f"{MOCK_SERVER_URL}/api/customers",
                params={"page": page, "limit": limit},
            )
            resp.raise_for_status()
            data = resp.json()

            all_customers.extend(data["data"])

            if page * limit >= data["total"]:
                break
            page += 1

    return all_customers


def upsert_customers(db: Session, customers: list[dict]) -> int:
    """Upsert customer records into PostgreSQL."""
    count = 0
    for c in customers:
        values = {
            "customer_id": c["customer_id"],
            "first_name": c["first_name"],
            "last_name": c["last_name"],
            "email": c["email"],
            "phone": c.get("phone"),
            "address": c.get("address"),
            "date_of_birth": date.fromisoformat(c["date_of_birth"]) if c.get("date_of_birth") else None,
            "account_balance": Decimal(str(c["account_balance"])) if c.get("account_balance") is not None else None,
            "created_at": datetime.fromisoformat(c["created_at"]) if c.get("created_at") else None,
        }

        stmt = insert(Customer).values(**values)
        stmt = stmt.on_conflict_do_update(
            index_elements=["customer_id"],
            set_={k: v for k, v in values.items() if k != "customer_id"},
        )
        db.execute(stmt)
        count += 1

    db.commit()
    return count
