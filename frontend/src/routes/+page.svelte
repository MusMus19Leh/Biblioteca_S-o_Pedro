
<script lang="ts">
    import { onMount } from 'svelte';

    interface Livro {
        codigo: number;
        titulo: string;
        genero: string;
        preco: number;
        quantidade: number;
    }

    interface Opcoes {
        generos: string[];
    }

    let livros = $state<Livro[]>([]);
    let generos = $state<string[]>([]);
    let carregando = $state(true);
    let erro = $state('');

    onMount(() => {
        carregarDashboard();
    });

    async function carregarDashboard() {
        
    carregando = true;
    erro = '';

    try {
        const resposta = await fetch(
            'http://127.0.0.1:5000/livros'
        );

        if (!resposta.ok) {
            throw new Error('Não foi possível carregar os livros.');
        }

        livros = await resposta.json();

        generos = [
            ...new Set(livros.map((livro) => livro.genero))
        ];

    } catch (falha) {
        erro = falha instanceof Error
            ? falha.message
            : 'Erro ao carregar o dashboard.';
    } finally {
        carregando = false;
    }

    }
    let totalLivros = $derived(livros.length);

    let totalEstoque = $derived(
        livros.reduce(
            (total, livro) => total + Number(livro.quantidade),
            0
        )
    );

    let estoqueBaixo = $derived(
        livros.filter((livro) => livro.quantidade <= 2).length
    );

    let livrosPorGenero = $derived(
        generos.map((genero) => ({
            nome: genero,
            quantidade: livros.filter(
                (livro) => livro.genero === genero
            ).length
        }))
    );
</script>

<svelte:head>
    <title>Início | Biblioteca São Pedro</title>
    <meta
        name="description"
        content="Painel inicial da Biblioteca São Pedro"
    />
</svelte:head>

<main class="dashboard">

    <header class="page-header">
        <div>
            <h1>Painel inicial</h1>
            <p>Bem-vindo à Biblioteca São Pedro!</p>
        </div>
    </header>

    {#if carregando}

        <p class="feedback">Carregando informações do acervo...</p>

    {:else if erro}

        <div class="feedback erro">
            {erro}
            <button onclick={carregarDashboard}>Tentar novamente</button>
        </div>

    {:else}

        <section class="dashboard-cards">

            <div class="card">
                <span>Total de livros</span>
                <h2>{totalLivros}</h2>
                <p>Livros cadastrados</p>
            </div>

            <div class="card">
                <span>Estoque disponível</span>
                <h2>{totalEstoque}</h2>
                <p>Exemplares no acervo</p>
            </div>

            <div class="card">
                <span>Estoque baixo</span>
                <h2>{estoqueBaixo}</h2>
                <p>Livros com 2 ou menos unidades</p>
            </div>

        </section>

        <section class="recent-activities">

            <h2>Resumo do acervo</h2>
            <p>Quantidade de livros cadastrados por gênero.</p>

            {#each livrosPorGenero as item}
                <div class="activity">
                    <div>
                        <h3>{item.nome}</h3>
                        <p>Livros cadastrados nesta categoria.</p>
                    </div>

                    <span>
                        {item.quantidade}
                        {item.quantidade === 1 ? 'livro' : 'livros'}
                    </span>
                </div>
            {/each}

            {#if generos.length === 0}
                <p class="feedback">Nenhum gênero disponível.</p>
            {/if}

        </section>

    {/if}

</main>

<style>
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

    .feedback {
        color: var(--marrom-suave);
        padding: 20px;
        text-align: center;
    }

    .erro {
        color: #a33;
    }

    .erro button {
        display: block;
        margin: 12px auto 0;
        padding: 8px 16px;
        border: 1px solid var(--borda);
        border-radius: 8px;
        background-color: var(--marfim);
        color: var(--marrom-cafe);
        cursor: pointer;
    }

    @media (max-width: 768px) {
        .dashboard-cards {
            grid-template-columns: 1fr;
        }
    }
</style>

