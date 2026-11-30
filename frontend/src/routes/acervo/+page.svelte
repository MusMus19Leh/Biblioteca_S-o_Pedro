
<svelte:head>
    <title>Acervo | Biblioteca São Pedro</title>
    <meta
        name="description"
        content="Gerenciamento do acervo de livros da Biblioteca São Pedro"
    />
</svelte:head>

<main class="acervo">
    <header class="page-header">
        <div>
            <h1>Acervo de livros</h1>
            <p>Consulte e gerencie os livros cadastrados na biblioteca.</p>
        </div>
    </header>
    
    <div class="toolbar">
        <input
            type="text"
            placeholder="Pesquisar por título, autor ou ISBN..."
        />
        <a href="/cadastro" class="btn-cadastrar">
        + Cadastrar livro
         </a>
    </div>
<section class="table-container">
    <table>
        <thead>
            <tr>
                <th>Código</th>
                <th>Título</th>
                <th>Autor</th>
                <th>ISBN</th>
                <th>Gênero</th>
                <th>Estado</th>
                <th>Preço</th>
                <th>Quantidade</th>
            </tr>
        </thead>

        <tbody>
            <tr>
                <td>001</td>
                <td>Livro de teste</td>
                <td>Autor de teste</td>
                <td>0000000000000</td>
                <td>Romance</td>
                <td>Bom</td>
                <td>R$ 35,00</td>
                <td>1</td>
            </tr>
        </tbody>
    </table>
</section>
</main>

<style>
    .acervo {
        padding: 40px;
    }

    .page-header {
        padding-bottom: 20px;
        border-bottom: 1px solid var(--borda);
        margin-bottom: 30px;
    }

    .page-header h1 {
        font-size: 30px;
        margin-bottom: 8px;
    }

    .page-header p {
        color: var(--marrom-suave);
        font-size: 15px;
    }

.toolbar {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 20px;
    margin-bottom: 25px;
}

.toolbar input {
    flex: 1;
    padding: 13px 16px;
    border: 1px solid var(--borda);
    border-radius: 8px;
    background-color: var(--marfim);
    color: var(--marrom-cafe);
    font-size: 14px;
    outline: none;
}

.toolbar input:focus {
    border-color: var(--rosa-antigo);
}

.btn-cadastrar {
    background-color: var(--rosa-antigo);
    color: var(--marfim);
    text-decoration: none;
    padding: 13px 20px;
    border-radius: 8px;
    font-weight: bold;
    font-size: 14px;
    white-space: nowrap;
    transition: background-color 0.2s ease;
}

.btn-cadastrar:hover {
    background-color: var(--marrom-suave);
}
  
</style>
