produtos = {}

def adicionar_produtos(produtos):
    nome_produto = input("Qual é o produto? ")
    preco = float(input("Qual é o valor do produto? "))
    quantidade = int(input("Qual é a quantidade de produtos? "))

    produtos[nome_produto] = {
        "quantidade": quantidade,
        "preço": preco
    }

def menu():
    print("Menu:")
    print("1. Adicionar produto")
    print("2. Listar produto")
    print("3. Remover produto")
    print("4. Atualizar quantidade")
    print("5. Sair")

def listar_produtos(produtos):
        for produto in sorted(produtos, key=lambda produto: produto.lower()):
             print(f"produto: {produto}, quantidade: {produtos[produto]['quantidade']}, preço: {produtos[produto]['preço']}")

def remover_produto(produtos):
    nome_produto = input("Qual produto deseja remover? ")

    if nome_produto in produtos:
        produtos.pop(nome_produto)
        print("Produto removido com sucesso.")
    else:
        print("Produto não encontrado.")

def atualizar_quantidade(produtos):
    nome_produto = input("Qual produto deseja atualizar a quantidade? ")
    if nome_produto in produtos:
        nova_quantidade = int(input("Qual é a nova quantidade? "))
        produtos[nome_produto]["quantidade"] = nova_quantidade
        print("Quantidade atualizada com sucesso.")
    else:
        print("Produto não encontrado.")

while True:
    menu()
    escolha = int(input("Escolha uma opção: "))

    if escolha == 1:
        adicionar_produtos(produtos)

    elif escolha == 2:
         listar_produtos(produtos)

    elif escolha == 3:
        remover_produto(produtos)

    elif escolha == 4:
        atualizar_quantidade(produtos)

    elif escolha == 5:
        break

    else:
        print("Opção ainda não implementada.")

            