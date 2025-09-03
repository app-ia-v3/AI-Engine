import mysql.connector
import pandas as pd
import json
import os
from datetime import datetime

EXPORT_DIR = "db_exports"

def default_serializer(o):
    if isinstance(o, (datetime,)):
        return o.isoformat()  # Convert datetime to string
    return str(o)  # fallback

def main():
    # Create export folder if it doesn't exist
    os.makedirs(EXPORT_DIR, exist_ok=True)

    conn = mysql.connector.connect(
        host="161.97.115.144",
        user="user_ia",
        password="password_ia",
        database="db_horarios_dev"
    )
    cursor = conn.cursor()

    cursor.execute("SHOW TABLES;")
    tables = [t[0] for t in cursor.fetchall()]

    db_info = {
        "database": "db_horarios_dev",
        "tables": []
    }

    for table in tables:
        print(f"\n📌 Extracting from {table} ...")
        cursor.execute(f"SELECT * FROM {table} LIMIT 10;")
        rows = cursor.fetchall()
        cols = [desc[0] for desc in cursor.description]

        # Add to JSON structure
        db_info["tables"].append({
            "table_name": table,
            "columns": cols,
            "sample_data": [
                dict(zip(cols, row)) for row in rows
            ]
        })

        # Save markdown preview inside folder
        # df = pd.DataFrame(rows, columns=cols)
        # md_path = os.path.join(EXPORT_DIR, f"{table}_sample.md")
        # with open(md_path, "w", encoding="utf-8") as f:
        #     f.write(df.to_markdown(index=False))

    # Save everything in a single JSON
    json_path = os.path.join(EXPORT_DIR, "database_overview.json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(db_info, f, indent=2, ensure_ascii=False, default=default_serializer)

    cursor.close()
    conn.close()
    print(f"\n✅ Export completed! All files saved in: {EXPORT_DIR}/")

if __name__ == "__main__":
    main()
