from dbConnect import get_connection

def create_user(name, email):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "INSERT INTO users (name, email) VALUES (%s, %s);",
                (name, email)
            )
            conn.commit()  

def get_users():
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT id, name FROM users;")
            return cur.fetchall()
        
def create_user_return_id(name, email):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "INSERT INTO users (name, email) VALUES (%s, %s) RETURNING id;",
                (name, email)
            )
            user_id = cur.fetchone()[0]
            conn.commit()
            return user_id

def user_exists(name):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT 1 FROM users WHERE name = %s LIMIT 1;",
                (name,)
            )
            return cur.fetchone() is not None
