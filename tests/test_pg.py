import os

import pytest

psycopg = pytest.importorskip("psycopg")

DSN = os.environ.get("DATABASE_URL")


@pytest.mark.skipif(not DSN, reason="DATABASE_URL is not set")
def test_server_version():
    with psycopg.connect(DSN) as conn, conn.cursor() as cur:
        cur.execute("select version()")
        row = cur.fetchone()
    assert row and "PostgreSQL" in row[0]
