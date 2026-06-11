import mysql.connector

conexao = mysql.connector.connect(
        host="localhost",
        user='root',
        password='Alpaca123@',
        database='sistema_vendas'
    )
cursor = conexao.cursor()

