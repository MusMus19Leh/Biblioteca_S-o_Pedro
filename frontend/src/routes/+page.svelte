
<svelte:head>
    <title>Início | Biblioteca São Pedro</title>
    <meta
        name="description"
        content="Painel inicial da Biblioteca São Pedro"
    />
</svelte:head>

<main class="dashboard">

    <section class="hero"></section>

    <section class="dashboard-cards">

        <div class="card">
            <span>Total de livros</span>
            <h2>120</h2>
            <p>Livros cadastrados</p>
        </div>

        <div class="card">
            <span>Estoque disponível</span>
            <h2>350</h2>
            <p>Exemplares no acervo</p>
        </div>

        <div class="card">
            <span>Vendas realizadas</span>
            <h2>45</h2>
            <p>Vendas registradas</p>
        </div>

    </section>

    <section class="recent-activities">

        <h2>Atividades recentes</h2>
        <p>Acompanhe as últimas movimentações da biblioteca.</p>

        <div class="activity">
            <div>
                <h3>Cadastro de livro</h3>
                <p>Um novo livro foi adicionado ao acervo.</p>
            </div>
            <span>Exemplo</span>
        </div>

        <div class="activity">
            <div>
                <h3>Registro de venda</h3>
                <p>Uma venda foi registrada no sistema.</p>
            </div>
            <span>Exemplo</span>
        </div>

    </section>

</main>

<style>
.hero {
    width: 100%;
    height: 320px;
    background-image: url('/biblioteca_sao_pedro_fundo.png');
    background-size: cover;
    background-position: center;
    background-repeat: no-repeat;
    border-radius: 15px;
    margin-bottom: 30px;
}
    .dashboard {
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

    .dashboard-cards {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 20px;
    }

    .card {
        background-color: var(--marfim);
        padding: 25px;
        border-radius: 12px;
        border: 1px solid var(--borda);
        transition: transform 0.2s ease, box-shadow 0.2s ease;
    }

    .card:hover {
        transform: translateY(-4px);
        box-shadow: 0 5px 15px rgba(89, 59, 50, 0.12);
    }

    .card span {
        color: var(--marrom-suave);
        font-size: 14px;
    }

    .card h2 {
        font-size: 30px;
        margin: 15px 0 8px;
        color: var(--marrom-cafe);
    }

    .card p {
        font-size: 13px;
        color: var(--marrom-suave);
    }

    .recent-activities {
        margin-top: 35px;
    }

    .recent-activities h2 {
        font-size: 22px;
        margin-bottom: 8px;
    }

    .recent-activities > p {
        color: var(--marrom-suave);
        font-size: 14px;
        margin-bottom: 20px;
    }

    .activity {
        display: flex;
        justify-content: space-between;
        align-items: center;
        background-color: var(--marfim);
        border: 1px solid var(--borda);
        border-radius: 10px;
        padding: 18px 22px;
        margin-bottom: 12px;
    }

    .activity h3 {
        font-size: 16px;
        margin-bottom: 5px;
    }

    .activity p {
        color: var(--marrom-suave);
        font-size: 13px;
    }

    .activity span {
        color: var(--rosa-antigo);
        font-size: 12px;
        font-weight: bold;
    }
</style>
