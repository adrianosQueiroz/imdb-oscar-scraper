import sqlite3
import pandas as pd

conn = sqlite3.connect('oscar_winners.db')
# Query para ver os 10 primeiros filmes e conferir Diretor/Ano
df = pd.read_sql_query("SELECT * FROM vencedores LIMIT 10", conn)
print(df)
conn.close()