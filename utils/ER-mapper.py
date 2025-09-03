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
    cursor = conn.cursor()

    # Query foreign keys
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
    relation_list = []

    # Prepare JSON structure
    for r in relations:
        relation_list.append({
            "table": r[0],
            "column": r[1],
            "constraint": r[2],
            "referenced_table": r[3],
            "referenced_column": r[4],
        })

    # Save JSON
    with open("schema_relations.json", "w", encoding="utf-8") as f:
        json.dump(relation_list, f, indent=2, ensure_ascii=False)

    print("✅ schema_relations.json generated!")

    # Generate ER diagram with Graphviz
    dot = Digraph(comment="ER Diagram", format="png")
    dot.attr("node", shape="box", style="filled", color="lightblue")

    for rel in relation_list:
        dot.edge(
            rel["table"],
            rel["referenced_table"],
            label=f'{rel["column"]} → {rel["referenced_column"]}'
        )

    dot.render("schema_relations", cleanup=True)
    print("✅ schema_relations.png generated!")

    cursor.close()
    conn.close()

if __name__ == "__main__":
    main()
