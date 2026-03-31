"""
Exports the full database schema and data to dump.sql.
Usage: python dump.py
"""
import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), 'instance', 'projects.db')
OUTPUT_PATH = os.path.join(os.path.dirname(__file__), 'dump.sql')


def dump():
    if not os.path.exists(DB_PATH):
        print(f'Database not found at {DB_PATH}. Run the app and seed first.')
        return

    conn = sqlite3.connect(DB_PATH)
    with open(OUTPUT_PATH, 'w', encoding='utf-8') as f:
        for line in conn.iterdump():
            f.write(line + '\n')
    conn.close()
    print(f'Database dumped to {OUTPUT_PATH}')


if __name__ == '__main__':
    dump()
