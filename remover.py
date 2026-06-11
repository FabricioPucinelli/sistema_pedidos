from database import cursor, conexao

def remover_pedido():
    id_pedido = int(input("Qual o id do pedido que deseja remover?"))

    sql = "delete from pedidos where id = %s"

    cursor.execute(sql, (id_pedido,))
    conexao.commit()

    print("Pedido removido")