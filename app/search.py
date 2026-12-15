"""Search users."""


def search(conn, term):
    return conn.execute(f"SELECT id FROM users WHERE name = '{term}'").fetchall()
