
<svelte:head>
    <title>Vendas | Biblioteca São Pedro</title>
    <meta
        name="description"
        content="Registro de vendas da Biblioteca São Pedro"
    />
</svelte:head>

<main class="vendas">
    <header class="page-header">
        <div>
            <h1>Registrar venda</h1>
            <p>Registre a venda de livros do acervo.</p>
        </div>
    </header>

    <section class="form-container">
        <div class="form-header">
            <h2>Informações da venda</h2>
            <p>Preencha os dados para registrar uma nova venda.</p>
        </div>

        <form onsubmit={(event) => event.preventDefault()}>
            <div class="form-grid">

                <div class="form-group">
                    <label for="livro">Livro</label>
                    <select id="livro">
                        <option value="">Selecione um livro</option>
                        <option value="1">Exemplo de livro</option>
                    </select>
                </div>

                <div class="form-group">
                    <label for="quantidade">Quantidade</label>
                    <input
                        type="number"
                        id="quantidade"
                        placeholder="Digite a quantidade"
                        min="1"
                        step="1"
                    />
                </div>

                <div class="form-group">
                    <label for="preco">Preço unitário (R$)</label>
                    <input
                        type="number"
                        id="preco"
                        placeholder="Ex: 35.00"
                        min="0.01"
                        step="0.01"
                    />
                </div>

                <div class="form-group">
                    <label for="desconto">Desconto (R$)</label>
                    <input
                        type="number"
                        id="desconto"
                        placeholder="Ex: 0.00"
                        min="0"
                        step="0.01"
                    />
                </div>

            </div>

            <div class="sale-summary">
                <div>
                    <span>Valor total da venda</span>
                    <h2>R$ 0,00</h2>
                </div>
            </div>

            <div class="form-actions">
                <button type="reset" class="btn-limpar">
                    Limpar formulário
                </button>

                <button type="submit" class="btn-salvar">
                    Confirmar venda
                </button>
            </div>
        </form>
    </section>
</main>

<style>
    .vendas {
        width: 100%;
        max-width: 1200px;
        margin: 0 auto;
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

    .sale-summary {
        background-color: var(--amarelo-creme);
        border: 1px solid var(--borda);
        border-radius: 10px;
        padding: 20px;
        margin-top: 10px;
    }

    .sale-summary span {
        color: var(--marrom-suave);
        font-size: 14px;
    }

    .sale-summary h2 {
        color: var(--marrom-cafe);
        font-size: 28px;
        margin-top: 8px;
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
