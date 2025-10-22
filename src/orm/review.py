import sqlite3


def main():
    # connect to db
    conn = sqlite3.connect("res/experiments.db")
    cursor = conn.cursor()

    # list tables
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = cursor.fetchall()
    print("Tables: ", [table[0] for table in tables])

    # list schema for all tables
    for table in tables:
        print()
        print(f"Schema for table: {table[0]}")
        cursor.execute("PRAGMA table_info(" + table[0] + ");")
        schema = cursor.fetchall()
        for row in schema:
            print(row)

    # list relationships for all tables
    for table in tables:
        print()
        print(f"Relationships for table: {table[0]}")
        cursor.execute("PRAGMA foreign_key_list(" + table[0] + ");")
        relationships = cursor.fetchall()
        for row in relationships:
            print(f"{row[2]} -> {row[3]} ({row[4]})")

    # close connection
    conn.close()


if __name__ == "__main__":
    main()
