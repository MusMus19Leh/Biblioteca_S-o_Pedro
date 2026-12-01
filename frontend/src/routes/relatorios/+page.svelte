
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
        carregarRelatorios();
    });

    async function carregarRelatorios() {
        carregando = true;
        erro = '';

        try {
            const [respostaLivros, respostaOpcoes] = await Promise.all([
                fetch('http://127.0.0.1:5000/livros'),
                fetch('http://127.0.0.1:5000/opcoes')
            ]);

            if (!respostaLivros.ok || !respostaOpcoes.ok) {
                throw new Error('Não foi possível carregar os relatórios.');
            }

            livros = await respostaLivros.json();

            const opcoes: Opcoes = await respostaOpcoes.json();
            generos = opcoes.generos;

        } catch (falha) {
            erro = falha instanceof Error
                ? falha.message
                : 'Erro ao carregar os relatórios.';
        } finally {
            carregando = false;
        }
    }

    let livrosEstoqueBaixo = $derived(
        livros.filter((livro) => livro.quantidade <= 2)
    );

    let valorTotalAcervo = $derived(
        livros.reduce(
            (total, livro) =>
                total + Number(livro.preco) * Number(livro.quantidade),
            0
        )
    );

    let livrosPorGenero = $derived(
        generos.map((genero) => ({
            nome: genero,
            quantidade: livros.filter(
                (livro) => livro.genero === genero
            ).length
        }))
    );

    function formatarMoeda(valor: number) {
        return valor.toLocaleString('pt-BR', {
            style: 'currency',
            currency: 'BRL'
        });
    }
</script>

<svelte:head>
    <title>Relatórios | Biblioteca São Pedro</title>
    <meta
        name="description"
        content="Relatórios administrativos da Biblioteca São Pedro"
    />
</svelte:head>

<main class="relatorios">

    <header class="page-header">
        <div>
            <h1>Relatórios</h1>
            <p>Acompanhe os indicadores e informações do acervo.</p>
        </div>
    </header>

    {#if carregando}
        <p class="feedback">Carregando relatórios...</p>

    {:else if erro}
        <div class="feedback erro">
            {erro}
            <button onclick={carregarRelatorios}>Tentar novamente</button>
        </div>

    {:else}

        <section class="report-cards">

            <div class="report-card">
                <span>Livros com estoque baixo</span>
                <h2>{livrosEstoqueBaixo.length.toString().padStart(2, '0')}</h2>
                <p>Livros com 2 ou menos unidades.</p>
            </div>

            <div class="report-card">
                <span>Gêneros cadastrados</span>
                <h2>{generos.length.toString().padStart(2, '0')}</h2>
                <p>Categorias disponíveis no sistema.</p>
            </div>

            <div class="report-card">
                <span>Valor total do acervo</span>
                <h2>{formatarMoeda(valorTotalAcervo)}</h2>
                <p>Valor estimado dos exemplares em estoque.</p>
            </div>

        </section>

        <section class="report-container">
            <div class="report-header">
                <h2>Livros por gênero</h2>
                <p>Distribuição dos livros cadastrados por categoria.</p>
            </div>

            <div class="genre-list">

                {#each livrosPorGenero as item}
                    <div class="genre-item">
                        <span>{item.nome}</span>
                        <strong>
                            {item.quantidade}
                            {item.quantidade === 1 ? 'livro' : 'livros'}
                        </strong>
                    </div>
                {/each}

            </div>
        </section>

        <section class="report-container">
            <div class="report-header">
                <h2>Estoque baixo</h2>
                <p>Livros que precisam de reposição no acervo.</p>
            </div>

            {#if livrosEstoqueBaixo.length > 0}

                {#each livrosEstoqueBaixo as livro}
                    <div class="stock-warning">
                        <div>
                            <h3>{livro.titulo}</h3>
                            <p>Código: {livro.codigo}</p>
                        </div>

                        <span>
                            {livro.quantidade}
                            {livro.quantidade === 1 ? 'unidade' : 'unidades'}
                        </span>
                    </div>
                {/each}

            {:else}
                <p class="empty-message">
                    Nenhum livro com estoque baixo.
                </p>
            {/if}

        </section>

    {/if}

</main>

<style>
.relatorios {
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

.report-cards {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 20px;
    margin-bottom: 30px;
}

.report-card {
    background-color: var(--marfim);
    border: 1px solid var(--borda);
    border-radius: 12px;
    padding: 25px;
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.report-card:hover {
    transform: translateY(-4px);
    box-shadow: 0 5px 15px rgba(89, 59, 50, 0.12);
}

.report-card span {
    color: var(--marrom-suave);
    font-size: 14px;
}

.report-card h2 {
    color: var(--marrom-cafe);
    font-size: 27px;
    margin: 15px 0 8px;
}

.report-card p {
    color: var(--marrom-suave);
    font-size: 13px;
}

.report-container {
    background-color: var(--marfim);
    border: 1px solid var(--borda);
    border-radius: 12px;
    padding: 25px;
    margin-bottom: 25px;
}

.report-header {
    padding-bottom: 18px;
    border-bottom: 1px solid var(--borda);
    margin-bottom: 18px;
}

.report-header h2 {
    color: var(--marrom-cafe);
    margin-bottom: 8px;
}

.report-header p {
    color: var(--marrom-suave);
    font-size: 14px;
}

.genre-list {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 12px;
}

.genre-item {
    display: flex;
    justify-content: space-between;
    align-items: center;
    background-color: var(--amarelo-creme);
    padding: 15px;
    border-radius: 8px;
    gap: 10px;
}

.genre-item span {
    color: var(--marrom-cafe);
    font-size: 13px;
}

.genre-item strong {
    color: var(--rosa-antigo);
    font-size: 13px;
}

.stock-warning {
    display: flex;
    justify-content: space-between;
    align-items: center;
    background-color: var(--amarelo-creme);
    border: 1px solid var(--borda);
    border-radius: 8px;
    padding: 16px 20px;
    margin-bottom: 12px;
    gap: 12px;
}

.stock-warning h3 {
    color: var(--marrom-suave);
    font-size: 14px;
    margin-bottom: 5px;
}

.stock-warning p {
    color: var(--marrom-suave);
    font-size: 12px;
}

.stock-warning > span {
    color: var(--rosa-antigo);
    font-size: 13px;
    font-weight: bold;
    white-space: nowrap;
}

.feedback,
.empty-message {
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
    .report-cards {
        grid-template-columns: 1fr;
    }

    .genre-list {
        grid-template-columns: 1fr;
    }
}
</style>
