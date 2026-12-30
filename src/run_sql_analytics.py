from pathlib import Path
import sqlite3
ROOT=Path(__file__).resolve().parents[1]; db=ROOT/'output'/'ecommerce_warehouse.db'
if not db.exists(): raise SystemExit('Run python src/run_pipeline.py first.')
sql=(ROOT/'sql'/'analytics.sql').read_text(encoding='utf-8')
with sqlite3.connect(db) as conn:
    for stmt in [x.strip() for x in sql.split(';') if x.strip()]:
        print('\n--- QUERY ---\n'+stmt); print(conn.execute(stmt).fetchall())
