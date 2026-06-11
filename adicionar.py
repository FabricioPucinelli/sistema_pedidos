from database import cursor, conexao

def adicionar_pedido():

    nome = input("Nome:") #variavel nome
    produto = input("Produto: ") #variavel produto

    quantidade = int(input("Quantidade: ")) #variavel qtd
    preco = float(input("Preco: ")) #variavel preco

    sql = """ insert into pedidos (
    nome, produto, quantidade, preco) values
    (%s, %s, %s, %s)""" 
    #comando sql para adicionar dados

    cursor.execute(sql, (nome, produto, quantidade, preco))
    #ligacao que permite que os dados sejam passados para o sql

    conexao.commit() #salva os dados inseridos

    print("Pedido adicionado!")
            