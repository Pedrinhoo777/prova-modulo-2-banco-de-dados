# import sqlite3

# conn = sqlite3.connect("Escola.db")
# cursor = conn.cursor()




# Criação da tabela ney ##############################################################

# cursor.execute("""
# CREATE TABLE IF NOT EXISTS alunos (
#     id INTEGER PRIMARY KEY AUTOINCREMENT,
#     nome TEXT NOT NULL,
#     idade INTEGER,
#     email TEXT NOT NULL
# )
# """)



# adicionando informações --###########################################################


# cursor.execute("INSERT INTO alunos (nome, idade, email) VALUES (?, ?, ?)", ("pedrokk", 29, "luan3771@gmail.com"))
# cursor.execute("INSERT INTO alunos (nome, idade, email) VALUES (?, ?, ?)", ("joaokk", 18, "pedrooli@gmail.com"))
# cursor.execute("INSERT INTO alunos (nome, idade, email) VALUES (?, ?, ?)", ("luankk", 17, "luara@gmail.com"))



# listando as lista ######################################################################


# cursor.execute("SELECT * FROM alunos")
# print(cursor.fetchall())



# Buscando pelos ID especifico ai pedro #####################################################


# cursor.execute("SELECT * FROM alunos WHERE id = '1'")
# print(cursor.fetchall())



# atualizando os registros  ##################################################


# cursor.execute(" UPDATE alunos SET email = 'luan3456@gmail.com' WHERE nome = 'fabricio' ")



# Deletando registros ##################################################################


# cursor.execute("DELETE  FROM  alunos WHERE id = '2'")

# cursor.execute("SELECT * FROM alunos")
# print(cursor.fetchall())







# conn.commit()
# conn.close()



# cabo