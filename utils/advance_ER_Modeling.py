import mysql.connector
import json
from graphviz import Digraph

def main():
    conn = mysql.connector.connect(
        host="161.97.115.144",
        user="user_ia",
        password="password_ia",
        database="db_horarios_dev"
    )
    cursor = conn.cursor(dictionary=True)

    # --------------------------
    # Step 1: Fetch all foreign key relations
    # --------------------------
    cursor.execute("""
        SELECT 
            TABLE_NAME,
            COLUMN_NAME,
            CONSTRAINT_NAME,
            REFERENCED_TABLE_NAME,
            REFERENCED_COLUMN_NAME
        FROM information_schema.KEY_COLUMN_USAGE
        WHERE TABLE_SCHEMA = 'db_horarios_dev'
          AND REFERENCED_TABLE_NAME IS NOT NULL;
    """)
    relations = cursor.fetchall()

    # --------------------------
    # Step 2: Collect all tables in relations
    # --------------------------
    tables_involved = set()
    for r in relations:
        tables_involved.add(r["TABLE_NAME"])
        tables_involved.add(r["REFERENCED_TABLE_NAME"])

    # --------------------------
    # Step 3: Collect column metadata for those tables
    # --------------------------
    table_columns = {}
    for table in tables_involved:
        cursor.execute(f"""
            SELECT 
                COLUMN_NAME,
                COLUMN_TYPE,
                IS_NULLABLE,
                COLUMN_KEY,
                COLUMN_DEFAULT,
                EXTRA
            FROM information_schema.COLUMNS
            WHERE TABLE_SCHEMA = 'db_horarios_dev'
              AND TABLE_NAME = '{table}';
        """)
        table_columns[table] = cursor.fetchall()

    # --------------------------
    # Step 4: Build JSON structure
    # --------------------------
    schema_info = {
        "database": "db_horarios_dev",
        "relations": [],
        "tables": {}
    }

    # Add tables with column info
    for table, cols in table_columns.items():
        schema_info["tables"][table] = [
            {
                "name": col["COLUMN_NAME"],
                "type": col["COLUMN_TYPE"],
                "nullable": col["IS_NULLABLE"],
                "key": col["COLUMN_KEY"],
                "default": col["COLUMN_DEFAULT"],
                "extra": col["EXTRA"]
            }
            for col in cols
        ]

    # Add relationships
    for rel in relations:
        schema_info["relations"].append({
            "table": rel["TABLE_NAME"],
            "column": rel["COLUMN_NAME"],
            "referenced_table": rel["REFERENCED_TABLE_NAME"],
            "referenced_column": rel["REFERENCED_COLUMN_NAME"],
            "constraint": rel["CONSTRAINT_NAME"]
        })

    # --------------------------
    # Step 5: Save JSON
    # --------------------------
    with open("schema_with_columns.json", "w", encoding="utf-8") as f:
        json.dump(schema_info, f, indent=2, ensure_ascii=False)

    print("✅ schema_with_columns.json generated!")

    # --------------------------
    # Step 6: Generate ER diagram
    # --------------------------
    dot = Digraph(comment="ER Diagram", format="png")
    dot.attr("node", shape="box", style="filled", color="lightblue")

    for table in schema_info["tables"]:
        # Create a compact label with table + columns
        label = f"{table}|"
        label += "\\l".join([col["name"] + " : " + col["type"] for col in schema_info["tables"][table]]) + "\\l"
        dot.node(table, label=label, shape="record")

    for rel in schema_info["relations"]:
        dot.edge(
            rel["table"],
            rel["referenced_table"],
            label=f'{rel["column"]} → {rel["referenced_column"]}'
        )

    dot.render("schema_with_columns", cleanup=True)
    print("✅ schema_with_columns.png generated!")

    cursor.close()
    conn.close()

if __name__ == "__main__":
    main()
