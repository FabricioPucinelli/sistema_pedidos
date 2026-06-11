from database import cursor #importa o cursor que permite enviar comandos SQL pela conexao

def listar_pedido():

    cursor.execute("Select * from pedidos") #permite executar o comando

    pedidos = cursor.fetchall() #me retorna uma lista com os dados

    if not pedidos:
        print("Nenhum pedido encontrado")
        return
    for pedido in pedidos:

        total = pedido[3] * float(pedido[4])

        print(
           f"ID: {pedido[0]} | "
           f"Cliente: {pedido[1]} | "
           f"Produto: {pedido[2]} | "
           f"Qtd: {pedido[3]} | "
           f"Preco: R${pedido[4]} |"
           f"total: R${total:.2f}"
    )

    
    