from Dados.dados import generos_aceitos, estados_aceitos

def cadastrar_livro(acervo_livros, isbns_cadastrados):
    """ livros novos para serem cadastro no acervo, que 
    recebe uma lista de livros com catalogo e o ISBNs já inseridos
    """

    print("\n Cadastro de livro")
    
    #TITULO
    while True:
        titulo = input("Digite o título do livro:")

        if titulo.strip() != "":
            break
        else:
            print("Está vazio. Por favor, preencha novamente seu título!")
    
    #AUTOR
    while True:
        autor = input("Digite o nome do autor:")

        if autor != "":
            break
        else:
            print("Está vazio. Por favor, preencha novamente o nome do autor!")

    #ISBN
    while True:
        isbn = input("Digite o ISBN do livro: ")

        if not isbn.isdigit():
            print("Erro: o ISBN deve conter apenas números.")

        elif len(isbn) != 13:
            print("Erro: o ISBN deve conter 13 dígitos.")

        elif isbn in isbns_cadastrados:
            print("Erro: este ISBN já está cadastrado.")

        else:
            break
    
    #GENERO
    while True:
        genero = input("Digite o gênero:")

        if genero in generos_aceitos:
            break
        else:
            print("Gênero de livro inváldos...") 
    
    #ESTADO
    print("Estados aceitos:", estados_aceitos)
    while True:
        estado = input("Digite o estado de conservação:")

        if estado in estados_aceitos:
            break
        else:
            print("Estado de livro inválido...")  

    #PREÇO
    while True:
        try:
            preco = float(input("Digite o preço:").replace(",","."))

            if preco > 0 and preco < float("inf"):
                break
            else:
                print("O preço precisa ser mais que 0(zero)...") 

        except ValueError:
            print("Digite um preço válido,por favor...")   

    #QUANTIDADE
    while True:
        try:
            quantidade = int(input("Digite a quantidade em estoque:"))

            if quantidade >= 0:
                break
            else:
                print("A quantidade não pdoe ser negativa...")
        except ValueError:                         
            print("Digite uma quantidade de estoque válida...")

#Códigos automático e únicos
    codigos_existentes = {
        livro["codigo"] for livro in acervo_livros
}
    codigo = max(codigos_existentes, default=0 ) + 1

#Registro de livro
    livro = {
        "codigo": codigo,
        "titulo": titulo,
        "autor": autor,
        "isbn": isbn,
        "genero": genero,
        "estado": estado,
        "preco": preco,
        "quantidade": quantidade
}

    acervo_livros.append(livro)
    isbns_cadastrados.add(isbn)

    print("Livro(os) cadastrado(os) com sucesso!!")
    print("Código gerado:",codigo)

# Requisitos 4 - Listar_licros
def listar_livros(acervo_livros):
    """
    Livros cadastrados no acervo 
    """

    print("\n Acervo de Livros")

    if not acervo_livros:
        print("O acervo está incompleto...")
        return

    print(f"{'código':<10} {'título':<28} {'autor':<20} {'gênero':<20} {'preço':<20} {'estoque':<10}")

    print("-" * 100)

    for livro in acervo_livros:
        titulo = livro["titulo"]

        if len(titulo) > 25:
            titulo = titulo[:22] + "..."

        print(f"{livro['codigo']:<10} {titulo:<28} {livro['autor']:<20} {livro['genero']:<20} R$ {livro['preco']:<9.2f} {livro['quantidade']:<10}")

 # Requisito 5 - Buscar livro
def buscar_livro(acervo_livros):

    print("BUSCAR LIVRO ")
    print("1 - Buscar pelo código")
    print("2 - Buscar pelo título")

    opcao_busca = input("Escolha uma opção: ")
    encontrado = []

    if opcao_busca == "1":
       try:
           codigo_busca = input("Digite o código: ").strip().lower()
           encontrados = [
            livro for livro in acervo_livros
            if livro["codigo"] == codigo_busca
        ]
       except ValueError:
           print("Digite um código válido...")
           return

    elif opcao_busca == "2":

        titulo_busca = input("Digite o título ou parte dele: ").strip().lower()

        if titulo_busca == "":
            print("Digite um título válido.")
            return

        encontrados = [
            livro for livro in acervo_livros
            if titulo_busca in livro["titulo"].lower()
        ]
    else:
        print("Opção de buscar inválida...")
        return
    if encontrados:
        print("Livros encontrados:")
        print("\n")
        
        for livro in encontrados:
            print("Código:", livro["codigo"])
            print("Título:", livro["titulo"])
            print("Autor:", livro["autor"])
            print("ISBN:", livro["isbn"])
            print("Gênero:", livro["genero"])
            print("Estado:", livro["estado"])
            print("Preço: R$:", f"{livro["preco"]:.2f}")
            print("Quantidade:", livro["quantidade"])
    else:
        print("Nenhum livro encontrado.")

# Requisito 6 - Editar Livro
def editar_livro(acervo_livros, isbns_cadastrados):

    print("Editar livro")
    try:

        codigo_busca = int(input("Digite o código do livro: "))
    except ValueError:
        print("Digite um código válido.")
        return
    for livro in acervo_livros:

        if livro["codigo"] == codigo_busca:
            print("Dados atuais do livro:")

            for campo, valor in livro.items():
                print(f"{campo}: {valor}")

            print("Clique em 'Enter' para manter o valor atual.")
        
        #Alter Titulo
            while True:
                novo_titulo = input("Digite um novo título:").strip()

                if novo_titulo == "":
                    break

                if novo_titulo:
                    livro["titulo"] = novo_titulo 
                    break  
        #Alterar Autor
            while True:
                novo_autor = input("Digite um novo autor:").strip()

                if novo_autor == "":
                    break

                if novo_autor:
                    livro["autor"] = novo_autor
                    break

        #Alterar Isbssn
            while True:
                novo_isbn = input("Digite um novo ISBN:").strip()
        
                if novo_isbn == "":
                    break
        
                if not novo_isbn.isdigit() or len(novo_isbn) != 13:
                   print("O ISBN deve possuir pelo menos 13 dígitos.")

                elif(
                    novo_isbn in isbns_cadastrados and novo_isbn != livro["isbn"]
                ):
                    print("Este ISBN já foi cadastrado.")
                else:
                    isbns_cadastrados.discard(livro["isbn"])
                    livro["isbn"] = novo_isbn
                    isbns_cadastrados.add(novo_isbn)
                    break  

        #Alterar Generpo
            print("Digite ourto gênero aceitos:", generos_aceitos)

            while True:
                novo_genero = input("Novo gênero:").strip()

                if novo_genero == "":
                    break
                
                elif novo_genero in generos_aceitos:
                    livro["genero"] = novo_genero
                    break
                
                else:
                    print("Gênero inválido...")

        #Alterar Estado:
            while True:
                novo_preco = input("Digite um novo preço: ").strip()

                if novo_preco == "":
                    break

                try:
                    novo_preco = float(
                        novo_preco.replace(",",".")
                    )          

                    if novo_preco > 0 and novo_preco < float("inf"):
                        livro["preco"] = novo_preco
                        break

                    else:
                        print("O preço deve ser maior que 0(zero...)")

                except ValueError:
                    print("Digite um preço válido.")        

        #Alterar Quantidade:
            while True:
                nova_quantidade = input("Nova quantidade: ").strip()

                if nova_quantidade == "":
                    break

                try:
                    nova_quantidade = int(nova_quantidade)

                    if nova_quantidade >= 0:
                        livro["quantidade"] = nova_quantidade
                        break

                    else:
                        print("A quantidade não pode ser negativa.")

                except ValueError:
                    print("Digite uma quantidade válida.")

            print("Livro atualizado com sucesso!")
            return

        print("Livro não encontrado.")

 # requisito 7- Registar vendas
def registrar_venda(acervo_livros):

    print("Registrar venda")

    try:

       codigo_buscar = input("Digite o codigo do livro:")

    except ValueError:
        print("Digite um código válido.")
        return
    
    for livro in acervo_livros:

        if str(livro["codigo"]).lower() == codigo_buscar.lower():

            print("Livro:", livro["titulo"])
            print(f"Preço:R$, {livro["preco"]:.2f}")
            print("Estado:", {livro["estado"]})
            print("Estoque disponível:", livro["quantidade"])

            if livro["quantidade"] == 0:
                print("livro sem estoque.")
                return

        while True:
            try:
                quantidade_vendida = int(
                    input("Digite a quantidade vendidade:"))

                if quantidade_vendida <= 0:
                    print("A quantidade vendida deve ser maior que zero.")

                elif quantidade_vendida > livro["quantidade"]:
                    print("Estoque insuficiente.")

                else:
                    break

            except ValueError:
                print("Digite uma quantidade válida:")

        valor_total = livro["preco"] * quantidade_vendida

        if livro["estado"].lower() == "regular":
            valor_total = valor_total * 0.80
            print("Desonto de 20% aplicado.")

        livro["quantidade"] -= quantidade_vendida

        print("venda registrada com sucesso!")
        print(f" valor total de venda: {valor_total:.2f}")
        print("Estoque restante", livro["quantidade"])

        return


print("livro não encontrado.")


# Requisito 8- excluir livros
def excluir_livro(acervo_livros, isbn_cadastrados):

    print("Excluir livro")

    try:
        codigo_busca = input("Digite o codigo do livro:").strip()
        
        livro_encontrado = None
        for livro in acervo_livros:
            if str(livro["codigo"]).lower() == codigo_busca:
                livro_encontrado = livro
                break
        if livro_encontrado is None:
            print("Livro não encontrado...")
            return
        print("Livro encontrado:",livro_encontrado["titulo"])

    except ValueError:
        print("Digite um código válido para excluir livro: ")

    while True:

        confirmacao = input("Deseja excluir o livro? (S/N):").strip().lower()
        if confirmacao == "S":

            isbn = livro["isbn"]
            acervo_livros.remove(livro)
            isbn_cadastrados.discard(isbn)

            print("Livro excluido com sucesso!")
            return

        elif confirmacao == "N":

            print("Exclusão cancelada...")
            return

        else:
            print("Opação invalida.Digite S ou N")
            return

print("Livro não encontado.")


# Requisito 9 - Relatórios

def relatorios(acervo_livros):

    print("Relatórios do acervo")

    if not acervo_livros:
        print("O acervo está vazio!")
        return

    print("\nLivros com estoque baixo")

    estoque_baixo = [
        livro for livro in acervo_livros if livro["quantidade"] <= 2
    ]

    if estoque_baixo:
        for livro in estoque_baixo:
            print(
               f"Código: {livro['codigo']} | "
               f"Título: {livro['titulo']} | "
               f"Quantidade: {livro['quantidade']}"
            )
    else:
        print("Nenhum livro com estoque baixo...")

    encontrou = False

    for livro in acervo_livros:

        if livro["quantidade"] <= 2:
            print("Título:", livro["titulo"])
            print("Quantidade:", livro["quantidade"])
            encontrou = True

    print("\nQuantidade de títulos por gênero")
    quantidade_generos = {
        genero: sum(
            1 for livro in acervo_livros if livro["geneoro"] == genero
        )
        for genero in generos_aceitos
    }
    for genero, quantidade in quantidade_generos.items():
        print(f"{genero}:{quantidade}")

    print("\nValor total do acervo")

    valor_total = sum(
        livro["preco"] * livro["qunatidade"] for livro in acervo_livros
    )
    print(f"Valor total: R$ {valor_total:.2f}")
