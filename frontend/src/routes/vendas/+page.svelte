
<script lang="ts">
    import { onMount } from 'svelte';

    interface Livro {
        codigo: number;
        titulo: string;
        autor: string;
        preco: number;
        quantidade: number;
        estado: string;
    }

    interface ResultadoVenda {
        mensagem?: string;
        erro?: string;
        livro?: string;
        quantidade_vendida?: number;
        preco_unitario?: number;
        valor_total?: number;
        estoque_restante?: number;
    }

    let livros = $state<Livro[]>([]);
    let codigoSelecionado = $state('');
    let quantidade = $state(1);
    let carregando = $state(true);
    let erro = $state('');
    let mensagem = $state('');
    let processando = $state(false);

    let desconto = $derived(0);

    let livroSelecionado = $derived(
        livros.find(
            (livro) => livro.codigo === Number(codigoSelecionado)
        )
    );

    let preco = $derived(livroSelecionado?.preco ?? 0);

    let total = $derived(
        Math.max(0, preco * quantidade - desconto)
    );

    let estoqueDisponivel = $derived(
        livroSelecionado?.quantidade ?? 0
    );

    onMount(() => {
        carregarLivros();
    });

    async function carregarLivros() {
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
        } catch (falha) {
            erro = falha instanceof Error
                ? falha.message
                : 'Erro ao carregar o acervo.';
        } finally {
            carregando = false;
        }
    }

    async function registrarVenda(event: SubmitEvent) {
        event.preventDefault();

        mensagem = '';
        erro = '';

        if (!livroSelecionado) {
            erro = 'Selecione um livro.';
            return;
        }

        if (
            !Number.isInteger(quantidade) ||
            quantidade <= 0
        ) {
            erro = 'Informe uma quantidade válida.';
            return;
        }

        if (quantidade > estoqueDisponivel) {
            erro = 'Quantidade maior que o estoque disponível.';
            return;
        }

        processando = true;

        try {
            const resposta = await fetch(
                'http://127.0.0.1:5000/vendas',
                {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json'
                    },
                    body: JSON.stringify({
                        codigo: livroSelecionado.codigo,
                        quantidade: quantidade
                    })
                }
            );

            const resultado: ResultadoVenda = await resposta.json();

            if (!resposta.ok) {
                throw new Error(
                    resultado.erro || 'Não foi possível registrar a venda.'
                );
            }

            mensagem =
                `Venda registrada! Total: ${formatarMoeda(resultado.valor_total ?? 0)}. ` +
                `Estoque restante: ${resultado.estoque_restante}.`;

            await carregarLivros();

            codigoSelecionado = '';
            quantidade = 1;
        } catch (falha) {
            erro = falha instanceof Error
                ? falha.message
                : 'Ocorreu um erro ao registrar a venda.';
        } finally {
            processando = false;
        }
    }

    function limparFormulario() {
        codigoSelecionado = '';
        quantidade = 1;
        erro = '';
        mensagem = '';
    }

    function formatarMoeda(valor: number) {
        return valor.toLocaleString('pt-BR', {
            style: 'currency',
            currency: 'BRL'
        });
    }
</script>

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

        <form onsubmit={registrarVenda}>
            <div class="form-grid">

                <div class="form-group">
                    <label for="livro">Livro</label>

                    <select
                        id="livro"
                        bind:value={codigoSelecionado}
                        required
                    >
                        <option value="">Selecione um livro</option>

                        {#each livros as livro}
                            <option
                                value={String(livro.codigo)}
                                disabled={livro.quantidade === 0}
                            >
                                {livro.titulo} — Estoque: {livro.quantidade}
                            </option>
                        {/each}
                    </select>

                    {#if carregando}
                        <small>Carregando livros...</small>
                    {:else if livros.length === 0}
                        <small>Nenhum livro cadastrado.</small>
                    {/if}
                </div>

                <div class="form-group">
                    <label for="quantidade">Quantidade</label>

                    <input
                        type="number"
                        id="quantidade"
                        bind:value={quantidade}
                        min="1"
                        max={estoqueDisponivel}
                        step="1"
                        required
                    />

                    {#if livroSelecionado}
                        <small>Disponível: {estoqueDisponivel} unidade(s)</small>
                    {/if}
                </div>

                <div class="form-group">
                    <label for="preco">Preço unitário (R$)</label>

                    <input
                        type="text"
                        id="preco"
                        value={formatarMoeda(preco)}
                        readonly
                    />
                </div>

                <div class="form-group">
                    <label for="desconto">Desconto (R$)</label>

                    <input
                        type="text"
                        id="desconto"
                        value={formatarMoeda(desconto)}
                        readonly
                    />
                </div>

            </div>

            <div class="sale-summary">
                <div>
                    <span>Valor total da venda</span>
                    <h2>{formatarMoeda(total)}</h2>
                </div>
            </div>

            {#if erro}
                <p class="feedback erro">{erro}</p>
            {/if}

            {#if mensagem}
                <p class="feedback sucesso">{mensagem}</p>
            {/if}

            <div class="form-actions">
                <button
                    type="button"
                    class="btn-limpar"
                    onclick={limparFormulario}
                >
                    Limpar formulário
                </button>

                <button
                    type="submit"
                    class="btn-salvar"
                    disabled={processando || carregando || !livroSelecionado}
                >
                    {processando ? 'Registrando...' : 'Confirmar venda'}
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

    .form-group small {
        color: var(--marrom-suave);
        font-size: 12px;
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

    .btn-salvar:disabled {
        opacity: 0.6;
        cursor: not-allowed;
    }

    .feedback {
        padding: 12px;
        border-radius: 8px;
        margin-top: 18px;
        font-size: 14px;
    }

    .erro {
        background-color: #f8dddd;
        color: #842929;
    }

    .sucesso {
        background-color: #dcefdc;
        color: #245c2c;
    }

    @media (max-width: 650px) {
        .form-grid {
            grid-template-columns: 1fr;
        }

        .form-container {
            padding: 20px;
        }

        .form-actions {
            flex-direction: column;
        }
    }
</style>
