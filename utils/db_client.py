# import mysql.connector

# DB_CONFIG = {
#     "host": "161.97.115.144",
#     "port": 3306,
#     "user": "user_ia",
#     "password": "password_ia",
#     "database": "db_horarios_dev"
# }

# def test_connection():
#     try:
#         conn = mysql.connector.connect(**DB_CONFIG)
#         if conn.is_connected():
#             print("✅ Connection successful!")
#             print("Server Info:", conn.get_server_info())
#         conn.close()
#     except mysql.connector.Error as e:
#         print("❌ Error while connecting:", e)

# if __name__ == "__main__":
#     test_connection()


import mysql.connector

DB_CONFIG = {
    "host": "161.97.115.144",
    "port": 3306,
    "user": "user_ia",
    "password": "password_ia",
    "database": "db_horarios_dev"
}

def show_tables():
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        cursor = conn.cursor()

        cursor.execute("SHOW TABLES;")
        tables = cursor.fetchall()

        print("📋 Tables in database:")
        for table in tables:
            print("-", table[0])

        cursor.close()
        conn.close()

    except mysql.connector.Error as e:
        print("❌ Error:", e)

if __name__ == "__main__":
    show_tables()
