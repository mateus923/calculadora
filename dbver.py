import sqlite3

from baseDados import DB_FILE, TABLE_NEME

connection = sqlite3.connect(DB_FILE)
cursor = connection.cursor()

sql = f"DELETE FROM {TABLE_NEME} SET  WHERE id=?"
cursor.execute(sql, (5,))

sql = f"UPDATE FROM {TABLE_NEME} WHERE id=?"
cursor.execute(sql, (5,))
connection.commit()
cursor.execute(f'SELECT * FROM {TABLE_NEME}')
dados = cursor.fetchall()

# Mostrar nomes das colunas
colunas = [desc[0] for desc in cursor.description]
print("Colunas:", colunas)

# Mostrar registros
for linha in dados:
    print(linha)
