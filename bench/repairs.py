"""Synthetic SQLite issue reports and independent grading fixtures."""

import re
import sqlite3
from collections import Counter

SCHEMA = "CREATE TABLE stores(id INTEGER PRIMARY KEY, region TEXT); CREATE TABLE orders(id INTEGER PRIMARY KEY, store_id INTEGER, amount INTEGER, status TEXT, day TEXT);"
STORES = [(1, "north"), (2, "south"), (3, "north"), (4, "west")]
# Store, amount, status, day of January 2026. IDs follow list order.
CASES = [
    [(1, 20, "paid", 1), (2, 15, "paid", 2), (1, 5, "void", 3), (3, 12, "paid", 4)],
    [
        (1, 10, "paid", 5),
        (1, 10, "paid", 6),
        (2, 99, "void", 1),
        (3, None, "paid", 5),
        (4, 20, "paid", 6),
    ],
    [
        (3, 7, "paid", 9),
        (2, 7, "paid", 1),
        (2, -3, "paid", 3),
        (3, 0, "void", 8),
        (1, 7, "paid", 1),
        (1, 7, "paid", 1),
    ],
    [],
    [
        (2, None, "paid", 2),
        (2, 0, "paid", 7),
        (1, 15, "void", 10),
        (4, -4, "paid", 1),
        (4, -1, "paid", 2),
        (4, 50, "void", 3),
    ],
]
TASKS = {
    "empty stores": (
        "Return every store id with its count of paid orders, including zero. Sort by id.",
        "SELECT store_id,count(*) FROM orders WHERE status='paid' GROUP BY store_id ORDER BY store_id",
        "SELECT s.id,count(o.id) FROM stores s LEFT JOIN orders o ON o.store_id=s.id AND o.status='paid' GROUP BY s.id ORDER BY s.id",
    ),
    "regional total": (
        "Return region and total paid amount per region, including regions with zero revenue. Treat missing amounts as zero. Sort by region.",
        "SELECT region,sum(amount) FROM stores JOIN orders ON stores.id=store_id GROUP BY region ORDER BY region",
        "SELECT region,coalesce(sum(CASE WHEN status='paid' THEN amount END),0) FROM stores LEFT JOIN orders ON stores.id=store_id GROUP BY region ORDER BY region",
    ),
    "latest receipt": (
        "Return store_id and order id of the latest paid order per store with paid orders. Break same-day ties by highest id. Sort by store_id.",
        "SELECT store_id,max(id) FROM orders GROUP BY store_id ORDER BY store_id",
        "SELECT store_id,id FROM (SELECT *,row_number() OVER(PARTITION BY store_id ORDER BY day DESC,id DESC) AS n FROM orders WHERE status='paid') WHERE n=1 ORDER BY store_id",
    ),
    "joint winners": (
        "Return all paid order ids tied for highest non-null paid amount, ascending. If none, return no rows.",
        "SELECT id FROM orders ORDER BY amount DESC LIMIT 1",
        "SELECT id FROM orders WHERE status='paid' AND amount=(SELECT max(amount) FROM orders WHERE status='paid') ORDER BY id",
    ),
    "inactive": (
        "Return only ids of stores without any paid order, sorted by id.",
        "SELECT DISTINCT store_id FROM orders WHERE status='void' ORDER BY store_id",
        "SELECT id FROM stores WHERE NOT EXISTS (SELECT 1 FROM orders WHERE store_id=stores.id AND status='paid') ORDER BY id",
    ),
    "week boundary": (
        "Return the number of paid orders and their total amount for January 1 through January 5, 2026 inclusive. Return zero for an empty sum.",
        "SELECT count(amount),sum(amount) FROM orders WHERE day<'2026-01-05'",
        "SELECT count(*),coalesce(sum(amount),0) FROM orders WHERE day BETWEEN '2026-01-01' AND '2026-01-05' AND status='paid'",
    ),
    "repeat sales": (
        "Return store_id and number of distinct days with paid orders for stores with at least two such days, sorted by store_id.",
        "SELECT store_id,count(*) FROM orders GROUP BY store_id HAVING count(*)>=2 ORDER BY store_id",
        "SELECT store_id,count(distinct day) FROM orders WHERE status='paid' GROUP BY store_id HAVING count(distinct day)>=2 ORDER BY store_id",
    ),
    "running balance": (
        "Return paid order id and cumulative paid amount within each store, accumulating in day then id order. Treat missing amounts as zero. Sort final rows by order id.",
        "SELECT id,sum(amount) OVER(ORDER BY day) FROM orders WHERE status='paid' ORDER BY id",
        "SELECT id,sum(coalesce(amount,0)) OVER(PARTITION BY store_id ORDER BY day,id) FROM orders WHERE status='paid' ORDER BY id",
    ),
}


def rows(case):
    return [(i, s, a, t, f"2026-01-{d:02}") for i, (s, a, t, d) in enumerate(case, 1)]


def prompt(task):
    issue, bug, _ = TASKS[task]
    return f"Repair this SQLite query. Output one SELECT or WITH statement only, ending with a semicolon. No markdown or explanation. Handle other datasets too.\n{SCHEMA}\nSample stores: {STORES}\nSample orders: {rows(CASES[0])}\nIssue: {issue}\nBroken query: {bug}"


def permit(code, a, b, *_):
    if (
        code == sqlite3.SQLITE_SELECT
        or code == sqlite3.SQLITE_READ
        and a in {"stores", "orders"}
        or code == sqlite3.SQLITE_FUNCTION
        and b
        in {
            "min",
            "max",
            "sum",
            "count",
            "avg",
            "total",
            "coalesce",
            "ifnull",
            "row_number",
            "rank",
            "dense_rank",
            "date",
            "round",
            "nullif",
            "iif",
            "abs",
            "lag",
            "lead",
            "first_value",
            "last_value",
            "strftime",
            "lower",
            "upper",
        }
    ):
        return sqlite3.SQLITE_OK
    return sqlite3.SQLITE_DENY


def query(sql, case):
    if not re.match(r"(?i)^(select|with)\b", sql.strip()) or len(sql) > 1500:
        return None
    db = sqlite3.connect(":memory:")
    try:
        db.executescript(SCHEMA)
        db.executemany("INSERT INTO stores VALUES (?,?)", STORES)
        db.executemany("INSERT INTO orders VALUES (?,?,?,?,?)", rows(case))
        db.execute("PRAGMA query_only=ON")
        db.setlimit(sqlite3.SQLITE_LIMIT_LENGTH, 16384)
        db.setlimit(sqlite3.SQLITE_LIMIT_COLUMN, 16)
        db.set_authorizer(permit)
        ticks = iter(range(100))
        db.set_progress_handler(lambda: next(ticks, None) is None, 200)
        result = db.execute(sql).fetchmany(50)
        return tuple(result) if len(result) < 50 else None
    except (sqlite3.Error, UnicodeError, OverflowError):
        return None
    finally:
        db.close()


def vote(trace):
    # Only the visible dataset may affect the decision.
    signatures = [query(t["sql"], CASES[0]) for t in trace]
    valid = Counter(x for x in signatures if x is not None)
    return signatures.index(valid.most_common(1)[0][0]) if valid else 0


def grade(task, sql):
    checks = []
    for case in CASES:
        expected = query(TASKS[task][2], case)
        assert expected is not None
        checks.append(query(sql, case) == expected)
    return checks


if __name__ == "__main__":
    for task, (_, bad, good) in TASKS.items():
        assert all(grade(task, good)) and not all(grade(task, bad)), task
        print(task, grade(task, bad))
