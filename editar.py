from database import cursor, conexao

def editar_pedido():
    id_pedido = int(input("editar pedido, ID: "))
    novo_preco = float(input("Digite o novo preco: "))

    sql = """update pedidos set preco = %s where id = %s"""

    cursor.execute(sql, (novo_preco, id_pedido))
    conexao.commit()

    print("Preco atualizado")