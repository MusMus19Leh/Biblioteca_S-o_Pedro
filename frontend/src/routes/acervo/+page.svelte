
<script>
    import { onMount } from 'svelte';

    let livros = $state([]);
    let busca = $state('');
    let carregando = $state(true);
    let erro = $state('');

    let livrosFiltrados = $derived(
        livros.filter((livro) => {
            const pesquisa = busca.toLowerCase().trim();

            return (
                String(livro.titulo).toLowerCase().includes(pesquisa) ||
                String(livro.autor).toLowerCase().includes(pesquisa) ||
                String(livro.isbn).includes(pesquisa)
            );
        })
    );

    onMount(() => {
        async function carregarLivros() {
            try {
                const resposta = await fetch(
                    'http://127.0.0.1:5000/livros'
                );

                if (!resposta.ok) {
                    throw new Error('Não foi possível carregar o acervo.');
                }

                livros = await resposta.json();

            } catch (erro) {
                erro = 'Não foi possível conectar ao servidor.';
            } finally {
                carregando = false;
            }
        }

        carregarLivros();
    });
</script>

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
            bind:value={busca}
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
                    <th>Ações</th>
                </tr>
            </thead>

            <tbody>
                {#if carregando}
                    <tr>
                        <td colspan="9" class="empty-state">
                            Carregando livros...
                        </td>
                    </tr>
                {:else if erro}
                    <tr>
                        <td colspan="9" class="empty-state">
                            {erro}
                        </td>
                    </tr>
                {:else if livrosFiltrados.length === 0}
                    <tr>
                        <td colspan="9" class="empty-state">
                            Nenhum livro encontrado.
                        </td>
                    </tr>
                {:else}
                    {#each livrosFiltrados as livro}
                        <tr>
                            <td>{String(livro.codigo).padStart(3, '0')}</td>
                            <td>{livro.titulo}</td>
                            <td>{livro.autor}</td>
                            <td>{livro.isbn}</td>
                            <td>{livro.genero}</td>
                            <td>{livro.estado}</td>
                            <td>
                                {Number(livro.preco).toLocaleString('pt-BR', {
                                    style: 'currency',
                                    currency: 'BRL'
                                })}
                            </td>
                            <td>
                                <span class:stock-low={livro.quantidade <= 2}>
                                    {livro.quantidade}
                                </span>
                            </td>
                            <td class="actions">
                                <button class="btn-edit" disabled>
                                    Editar
                                </button>
                                <button class="btn-delete" disabled>
                                    Excluir
                                </button>
                            </td>
                        </tr>
                    {/each}
                {/if}
            </tbody>
        </table>

        <div class="table-footer">
            <p>
                Exibindo {livrosFiltrados.length}
                {livrosFiltrados.length === 1 ? 'livro' : 'livros'}
                {busca ? ' encontrados.' : ' cadastrados.'}
            </p>
        </div>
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

    .table-container {
        background-color: var(--marfim);
        border: 1px solid var(--borda);
        border-radius: 12px;
        overflow: hidden;
    }

    table {
        width: 100%;
        border-collapse: collapse;
        text-align: left;
    }

    thead {
        background-color: var(--marrom-cafe);
        color: var(--marfim);
    }

    th {
        padding: 16px 12px;
        font-size: 13px;
        font-weight: bold;
    }

    td {
        padding: 16px 12px;
        font-size: 13px;
        border-bottom: 1px solid var(--borda);
    }

    tbody tr:hover {
        background-color: var(--amarelo-creme);
    }

    tbody tr:last-child td {
        border-bottom: none;
    }

    .actions {
        display: flex;
        gap: 8px;
    }

    .btn-edit,
    .btn-delete {
        border: none;
        padding: 8px 12px;
        border-radius: 6px;
        color: var(--marfim);
        font-size: 12px;
        font-weight: bold;
        cursor: pointer;
    }

    .btn-edit {
        background-color: var(--marrom-suave);
    }

    .btn-edit:hover {
        background-color: var(--marrom-cafe);
    }

    .btn-delete {
        background-color: var(--rosa-antigo);
    }

    .btn-delete:hover {
        background-color: #B56F7A;
    }

    .btn-edit:disabled,
    .btn-delete:disabled {
        opacity: 0.6;
        cursor: not-allowed;
    }

    .stock-low {
        display: inline-block;
        background-color: var(--rosa-claro);
        color: var(--marrom-cafe);
        padding: 5px 10px;
        border-radius: 6px;
        font-weight: bold;
        font-size: 12px;
    }

    .empty-state {
        text-align: center;
        padding: 30px;
        color: var(--marrom-suave);
        font-size: 14px;
        font-style: italic;
    }

    .table-footer {
        padding: 16px 20px;
        border-top: 1px solid var(--borda);
        background-color: var(--marfim);
        color: var(--marrom-suave);
        font-size: 13px;
    }
</style>
