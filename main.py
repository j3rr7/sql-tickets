import os
import json
import psycopg2
from psycopg2 import sql
from dotenv import load_dotenv

load_dotenv()   

DSN = os.getenv("DATABASE_URL")

CREATE_TABLE = """
DROP TABLE IF EXISTS public.tickets;
CREATE TABLE IF NOT EXISTS public.tickets (
  id BIGSERIAL PRIMARY KEY,
  subject TEXT NOT NULL,
  description TEXT,
  status SMALLINT NOT NULL DEFAULT 0,
  priority SMALLINT NOT NULL DEFAULT 3 CHECK (priority BETWEEN 1 AND 5),
  metadata JSONB DEFAULT '{}'::jsonb,
  is_deleted BOOLEAN NOT NULL DEFAULT FALSE,
  created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
  updated_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
);
"""

INSERT_SAMPLE = """
INSERT INTO public.tickets (subject, description, status, priority, metadata)
VALUES
  ('Cannot login to account','User reports invalid credentials.',0,2,'{}'::jsonb),
  ('Payment failed','Error on checkout',1,1,'{\"order_id\":1234}'::jsonb)
RETURNING id, created_at, updated_at;
"""

def create_table(cur: psycopg2.extensions.cursor) -> None:
    """Create the tickets table"""
    cur.execute(CREATE_TABLE)
    print("Table created successfully.")


def insert_sample(cur: psycopg2.extensions.cursor) -> None:
    """Insert some sample data"""
    cur.execute(INSERT_SAMPLE)
    rows = cur.fetchall()
    for row in rows:
        print(f"Inserted ticket with ID {row[0]} at {row[1]} (updated at {row[2]})")


def select_all(cur: psycopg2.extensions.cursor) -> None:
    """Select all tickets"""
    cur.execute(
        """
        SELECT id, subject, status, priority, created_at, metadata
        FROM public.tickets;
        """
    )
    rows = cur.fetchall()
    for row in rows:
        print(f"\n{'-' * 30}\n")
        print(f"Ticket ID: {row[0]}")
        print(f"Subject: {row[1]}")
        print(f"Status: {row[2]}")
        print(f"Priority: {row[3]}")
        print(f"Created At: {row[4].strftime('%Y-%m-%d %H:%M:%S')}")

        # Fetch metadata
        print(f"Metadata for Ticket ID {row[0]}:")
        print(json.dumps(row[5], indent=4))


def main() -> None:
    """Main function"""
    with psycopg2.connect(DSN) as conn:
        with conn.cursor() as cur:
            create_table(cur)
            insert_sample(cur)
            select_all(cur)
        conn.commit()

if __name__ == "__main__":
    main()
