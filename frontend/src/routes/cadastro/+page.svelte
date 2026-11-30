
<svelte:head>
    <title>Cadastrar livro | Biblioteca São Pedro</title>
    <meta
        name="description"
        content="Cadastro de livros da Biblioteca São Pedro"
    />
</svelte:head>

<main class="cadastro">
    <header class="page-header">
        <div>
            <h1>Cadastrar livro</h1>
            <p>Adicione novos livros ao acervo da biblioteca.</p>
        </div>
    </header>

    <section class="form-container">
        <div class="form-header">
            <h2>Informações do livro</h2>
            <p>Preencha os dados para cadastrar um novo exemplar.</p>
        </div>

        <form onsubmit={(event) => event.preventDefault()}>
            <div class="form-grid">

                <div class="form-group">
                    <label for="titulo">Título do livro</label>
                    <input
                        type="text"
                        id="titulo"
                        placeholder="Digite o título do livro"
                    />
                </div>

                <div class="form-group">
                    <label for="autor">Autor</label>
                    <input
                        type="text"
                        id="autor"
                        placeholder="Digite o nome do autor"
                    />
                </div>

                <div class="form-group">
                    <label for="isbn">ISBN</label>
                    <input
                        type="text"
                        id="isbn"
                        placeholder="Digite os 13 números do ISBN"
                        maxlength="13"
                    />
                </div>

                <div class="form-group">
                    <label for="genero">Gênero</label>
                    <select id="genero">
                        <option value="">Selecione o gênero</option>
                        <option value="Romance">Romance</option>
                        <option value="Ficção Científica">Ficção Cietífica</option>
                        <option value="Distopia">Distopia</option>
                        <option value="Suspense/Policial">Suspense/Policial</option>
                        <option value="Terror/Horror">Terror/Horror</option>
                        <option value="Aventura">Aventura</option>
                        <option value="Contos/Crônicas">Contos/Crônicas</option>
                         <option value="Poesia">Poesia</option>
                          <option value="HQs/Manga">Manga</option>
                    </select>
                </div>

                <div class="form-group">
                    <label for="estado">Estado de conservação</label>
                    <select id="estado">
                        <option value="">Selecione o estado</option>
                        <option value="Novos">Novos</option>
                        <option value="Siminovos">Siminovos</option>
                        <option value="Usados">Usados</option>
                    </select>
                </div>

                <div class="form-group">
                    <label for="preco">Preço (R$)</label>
                    <input
                        type="number"
                        id="preco"
                        placeholder="Ex: 35.00"
                        min="0.01"
                        step="0.01"
                    />
                </div>

                <div class="form-group">
                    <label for="quantidade">Quantidade em estoque</label>
                    <input
                        type="number"
                        id="quantidade"
                        placeholder="Ex: 10"
                        min="0"
                        step="1"
                    />
                </div>

            </div>

            <div class="form-actions">
                <button type="reset" class="btn-limpar">
                    Limpar formulário
                </button>

                <button type="submit" class="btn-salvar">
                    Cadastrar livro
                </button>
            </div>
        </form>
    </section>
</main>

<style>
    .cadastro {
        padding: 35px;
    }

    .form-container {
        background-color: var(--marfim);
        border: 1px solid var(--borda);
        border-radius: 12px;
        padding: 30px;
        max-width: 850px;
        margin: 0 auto;
    }

    .form-header {
        margin-bottom: 25px;
        padding-bottom: 20px;
        border-bottom: 1px solid var(--borda);
    }

    .form-header h2 {
        font-size: 22px;
        margin-bottom: 8px;
        color: var(--marrom-cafe);
    }

    .form-header p {
        color: var(--marrom-suave);
        font-size: 14px;
    }

    .form-grid {
        display: grid;
        grid-template-columns: repeat(2, 1fr);
        gap: 5px 25px;
    }

    .form-group {
        display: flex;
        flex-direction: column;
        gap: 8px;
        margin-bottom: 20px;
    }

    .form-group label {
        font-size: 14px;
        font-weight: bold;
        color: var(--marrom-cafe);
    }

    .form-group input,
    .form-group select {
        width: 100%;
        padding: 13px 15px;
        border: 1px solid var(--borda);
        border-radius: 8px;
        background-color: var(--marfim);
        color: var(--marrom-cafe);
        font-size: 14px;
        outline: none;
        font-family: var(--fonte-textos);
    }

    .form-group input:focus,
    .form-group select:focus {
        border-color: var(--rosa-antigo);
    }

    .form-actions {
        display: flex;
        justify-content: flex-end;
        gap: 12px;
        margin-top: 30px;
        padding-top: 20px;
        border-top: 1px solid var(--borda);
    }

    .btn-limpar,
    .btn-salvar {
        padding: 12px 22px;
        border: none;
        border-radius: 8px;
        font-size: 14px;
        font-weight: bold;
        cursor: pointer;
        transition: background-color 0.2s ease;
    }

    .btn-limpar {
        background-color: var(--amarelo-creme);
        color: var(--marrom-cafe);
    }

    .btn-limpar:hover {
        background-color: var(--borda);
    }

    .btn-salvar {
        background-color: var(--rosa-antigo);
        color: var(--marfim);
    }

    .btn-salvar:hover {
        background-color: var(--marrom-suave);
    }
</style>
