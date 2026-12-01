# Sebo de Livros - Biblioteca São Pedro

Sistema simples em Python para gerenciamento do acervo de um sebo de livros diretamente pelo terminal.

## Como o projeto funciona

Ao iniciar, o programa carrega os dados já salvos do acervo e exibe um menu interativo no terminal. A cada alteração realizada (cadastro, edição, venda ou exclusão), o sistema salva automaticamente as mudanças no arquivo do acervo.

### Funcionalidades

- **Cadastrar livro:** Adiciona novos livros ao acervo validando título, autor e ISBN único de 13 dígitos.
- **Listar livros:** Exibe na tela todos os livros cadastrados com código, título, autor, gênero, preço e quantidade em estoque.
- **Buscar livros:** Permite procurar livros específicos pelo ISBN ou pelo título.
- **Editar livros:** Atualiza as informações de um livro já cadastrado (título, autor, ISBN, gênero, estado, preço e quantidade).
- **Registrar vendas:** Dá baixa no estoque conforme a quantidade vendida e aplica automaticamente 20% de desconto para livros em estado "regular".
- **Excluir livros:** Remove um livro do acervo após confirmação do usuário.
- **Relatórios:** Mostra os livros com estoque baixo (2 unidades ou menos), a quantidade de títulos por gênero e o valor total do acervo.

## Integrantes

- Letícia Leandro - MusMus19Leh
- Francisco Clayton - Borges-ctrl
- Eraldo - eraldojr2017

## Repositório do projeto

[GitHub - Biblioteca São Pedro](https://github.com/MusMus19Leh/Biblioteca_S-o_Pedro)
