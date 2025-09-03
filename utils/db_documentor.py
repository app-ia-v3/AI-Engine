import mysql.connector

DB_CONFIG = {
    "host": "161.97.115.144",
    "port": 3306,
    "user": "user_ia",
    "password": "password_ia",
    "database": "db_horarios_dev"
}

def connect_db():
    return mysql.connector.connect(**DB_CONFIG)

def generate_documentation():
    conn = connect_db()
    cursor = conn.cursor(dictionary=True)

    # Get all tables
    cursor.execute("SHOW TABLES;")
    tables = [row[f"Tables_in_{DB_CONFIG['database']}"] for row in cursor.fetchall()]

    doc_lines = [f"# Database Documentation: {DB_CONFIG['database']}\n"]

    for table in tables:
        doc_lines.append(f"\n## Table: `{table}`\n")

        # Table structure
        cursor.execute(f"SHOW FULL COLUMNS FROM {table};")
        columns = cursor.fetchall()

        doc_lines.append("| Column | Type | Null | Key | Default | Extra | Comment |")
        doc_lines.append("|--------|------|------|-----|---------|-------|---------|")

        for col in columns:
            doc_lines.append(
                f"| {col['Field']} | {col['Type']} | {col['Null']} | {col['Key']} | "
                f"{col['Default']} | {col['Extra']} | {col['Comment']} |"
            )

        # Foreign keys
        cursor.execute(f"""
            SELECT 
                COLUMN_NAME, 
                REFERENCED_TABLE_NAME, 
                REFERENCED_COLUMN_NAME 
            FROM INFORMATION_SCHEMA.KEY_COLUMN_USAGE
            WHERE TABLE_SCHEMA = '{DB_CONFIG['database']}' 
              AND TABLE_NAME = '{table}'
              AND REFERENCED_TABLE_NAME IS NOT NULL;
        """)
        fks = cursor.fetchall()

        if fks:
            doc_lines.append("\n**Foreign Keys:**")
            for fk in fks:
                doc_lines.append(
                    f"- `{fk['COLUMN_NAME']}` → `{fk['REFERENCED_TABLE_NAME']}.{fk['REFERENCED_COLUMN_NAME']}`"
                )

    conn.close()

    # Save to Markdown file
    with open("db_schema.md", "w", encoding="utf-8") as f:
        f.write("\n".join(doc_lines))

    print("✅ Database documentation generated: db_schema.md")

if __name__ == "__main__":
    generate_documentation()
    
