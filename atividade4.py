#4- Faça um programa em Py que alimente um vetor, com um número de posições definidas pelo usuário. 
# Este vetor deverá armazenar um conjunto de nomes em diferentes posições. Crie um mecanismo para 
# alimentar elementos no vetor e pesquisar por um valor existente.
# ======== MENU ======== 
#1) Cadastrar nome 
#2) Pesquisar nome 
#3) Listar todos os nome 
#0) Sair do programa 
#Digite sua escolha:

nome = []

quantidade = int(input("Digite a quantidade de nomes que deseja cadastrar: "))

opcao = 1

while opcao != 0:

    print("\n....MENU....")
    print("1) Cadastrar nome")
    print("2) Pesquisar nome")
    print("3) Listar todos os nomes")
    print("0) Sair do programa")

    opcao = int(input("Digite sua escolha: "))

    if opcao == 1:

        if len(nome) < quantidade:
            nome.append(input("Digite o nome: "))
            print("Nome cadastrado com sucesso!")

        else:
            print("Vetor cheio! Não é possível cadastrar mais nomes.")

    elif opcao == 2:

        pesquisa = input("Digite o nome que deseja pesquisar: ")

        if pesquisa in nome:
            print("Nome encontrado")

        else:
            print("Nome não encontrado")

    elif opcao == 3:

        for i in range(len(nome)):
            print(nome[i])

    elif opcao == 0:
        print("Programa encerrado!")

    else:
        print("Opção inválida!")
