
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
</style>
