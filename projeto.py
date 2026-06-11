from adicionar import adicionar_pedido
from editar import editar_pedido
from listar import listar_pedido
from remover import remover_pedido

while True:
    print("\n ===== SISTEMA DE PEDIDOS =====")
    print("1 - Adicionar pedido")
    print("2 - Editar pedido")
    print("3 - Remover pedido")
    print("4 - Listar pedidos")
    print("5 - Sair")

    opcao = input("Digite a opcao desejada: ")

    if opcao == '1':
        adicionar_pedido()
    elif opcao == '2':
        editar_pedido()
    elif opcao == '3':
        remover_pedido()
    elif opcao == '4':
        listar_pedido()
    elif opcao == '5':
        print("Saindo")
        break
    else:
        print("Opcao invalida, tente novamente")


