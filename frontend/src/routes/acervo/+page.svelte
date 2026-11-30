
<script lang="ts">
    import { onMount } from 'svelte';

    interface Livro {
        codigo: number;
        titulo: string;
        autor: string;
        isbn: string;
        genero: string;
        estado: string;
        preco: number;
        quantidade: number;
    }

    interface LivroEditando {
        codigo: number;
        titulo: string;
        autor: string;
        isbn: string;
        genero: string;
        estado: string;
        preco: string;
        quantidade: string;
    }

    interface Opcoes {
        generos: string[];
        estados: string[];
    }

    interface ResultadoEdicao {
        mensagem: string;
        livro: Livro;
        erro?: string;
    }

    interface ResultadoExclusao {
        mensagem?: string;
        erro?: string;
    }

    let livros = $state<Livro[]>([]);
    let generos = $state<string[]>([]);
    let estados = $state<string[]>([]);

    let busca = $state('');
    let carregando = $state(true);
    let erro = $state('');

    let modalAberto = $state(false);
    let salvando = $state(false);
    let erroEdicao = $state('');

    let livroEditando = $state<LivroEditando>({
        codigo: 0,
        titulo: '',
        autor: '',
        isbn: '',
        genero: '',
        estado: '',
        preco: '',
        quantidade: ''
    });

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

    // Carregar livros e opções da API
    onMount(() => {
        async function carregarDados() {
            try {
                const respostaLivros = await fetch(
                    'http://127.0.0.1:5000/livros'
                );

                if (!respostaLivros.ok) {
                    throw new Error('Não foi possível carregar o acervo.');
                }

                livros = await respostaLivros.json();

                const respostaOpcoes = await fetch(
                    'http://127.0.0.1:5000/opcoes'
                );

                if (!respostaOpcoes.ok) {
                    throw new Error('Não foi possível carregar as opções.');
                }

                const opcoes: Opcoes = await respostaOpcoes.json();

                generos = opcoes.generos;
                estados = opcoes.estados;

            } catch {
                erro = 'Não foi possível carregar os dados do acervo.';
            } finally {
                carregando = false;
            }
        }

        carregarDados();
    });

    // Abrir a janela de edição
    function abrirEdicao(livro: Livro) {
        livroEditando = {
            codigo: livro.codigo,
            titulo: livro.titulo,
            autor: livro.autor,
            isbn: livro.isbn,
            genero: livro.genero,
            estado: livro.estado,
            preco: String(livro.preco),
            quantidade: String(livro.quantidade)
        };

        erroEdicao = '';
        modalAberto = true;
    }

    // Fechar a janela de edição
    function fecharEdicao() {
        modalAberto = false;
        erroEdicao = '';
    }

    // Salvar as alterações do livro
    async function salvarEdicao(event: SubmitEvent) {
        event.preventDefault();

        erroEdicao = '';
        salvando = true;

        try {
            const resposta = await fetch(
                `http://127.0.0.1:5000/livros/${livroEditando.codigo}`,
                {
                    method: 'PUT',
                    headers: {
                        'Content-Type': 'application/json'
                    },
                    body: JSON.stringify({
                        ...livroEditando,
                        preco: Number(livroEditando.preco),
                        quantidade: Number(livroEditando.quantidade)
                    })
                }
            );

            const resultado: ResultadoEdicao = await resposta.json();

            if (!resposta.ok) {
                throw new Error(
                    resultado.erro || 'Não foi possível editar o livro.'
                );
            }

            livros = livros.map((livro) =>
                livro.codigo === resultado.livro.codigo
                    ? resultado.livro
                    : livro
            );

            fecharEdicao();

            window.alert('Livro atualizado com sucesso!');

        } catch (falha) {
            if (falha instanceof Error) {
                erroEdicao = falha.message;
            } else {
                erroEdicao = 'Ocorreu um erro ao editar o livro.';
            }
        } finally {
            salvando = false;
        }
    }

    // Excluir um livro do acervo
    async function excluirLivro(livro: Livro) {

        // Mostrar no console qual livro foi selecionado
        console.log("Livro selecionado:", livro);

        const confirmar = window.confirm(
            `Deseja realmente excluir o livro "${livro.titulo}"?`
        );

        if (!confirmar) {
            return;
        }

        try {
            const resposta = await fetch(
                `http://127.0.0.1:5000/livros/${livro.codigo}`,
                {
                    method: 'DELETE'
                }
            );

            const resultado: ResultadoExclusao = await resposta.json();

            if (!resposta.ok) {
                throw new Error(
                    resultado.erro || 'Não foi possível excluir o livro.'
                );
            }

            livros = livros.filter(
                (item) => item.codigo !== livro.codigo
            );

            window.alert('Livro excluído com sucesso!');

        } catch (falha) {
            if (falha instanceof Error) {
                window.alert(falha.message);
            } else {
                window.alert('Ocorreu um erro ao excluir o livro.');
            }
        }
    }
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
                                <button
                                    class="btn-edit"
                                    onclick={() => abrirEdicao(livro)}
                                >
                                    Editar
                                </button>

                                <button
                                    class="btn-delete"
                                    onclick={() => excluirLivro(livro)}
                                >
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

{#if modalAberto}
    <div class="modal-overlay">
        <div
            class="modal"
            role="dialog"
            aria-modal="true"
            aria-labelledby="titulo-modal"
            tabindex="-1"
        >
            <header class="modal-header">
                <div>
                    <h2 id="titulo-modal">Editar livro</h2>
                    <p>Altere as informações do livro selecionado.</p>
                </div>

                <button
                    type="button"
                    class="btn-fechar"
                    onclick={fecharEdicao}
                    aria-label="Fechar janela"
                >
                    ×
                </button>
            </header>

            <form onsubmit={salvarEdicao} novalidate>
                <div class="form-grid">
                    <div class="form-group">
                        <label for="titulo">Título</label>
                        <input
                            id="titulo"
                            type="text"
                            bind:value={livroEditando.titulo}
                            required
                        />
                    </div>

                    <div class="form-group">
                        <label for="autor">Autor</label>
                        <input
                            id="autor"
                            type="text"
                            bind:value={livroEditando.autor}
                            required
                        />
                    </div>

                    <div class="form-group">
                        <label for="isbn">ISBN</label>
                        <input
                            id="isbn"
                            type="text"
                            bind:value={livroEditando.isbn}
                            maxlength="13"
                            minlength="13"
                            pattern="[0-9]{13}"
                            title="Digite exatamente 13 números, sem hífen ou espaço."
                            required
                        />
                    </div>

                    <div class="form-group">
                        <label for="genero">Gênero</label>
                        <select
                            id="genero"
                            bind:value={livroEditando.genero}
                            required
                        >
                            {#each generos as genero}
                                <option value={genero}>{genero}</option>
                            {/each}
                        </select>
                    </div>

                    <div class="form-group">
                        <label for="estado">Estado de conservação</label>
                        <select
                            id="estado"
                            bind:value={livroEditando.estado}
                            required
                        >
                            {#each estados as estado}
                                <option value={estado}>{estado}</option>
                            {/each}
                        </select>
                    </div>

                    <div class="form-group">
                        <label for="preco">Preço (R$)</label>
                        <input
                            id="preco"
                            type="number"
                            min="0.01"
                            step="0.01"
                            bind:value={livroEditando.preco}
                            required
                        />
                    </div>

                    <div class="form-group">
                        <label for="quantidade">Quantidade em estoque</label>
                        <input
                            id="quantidade"
                            type="number"
                            min="0"
                            step="1"
                            bind:value={livroEditando.quantidade}
                            required
                        />
                    </div>
                </div>

                {#if erroEdicao}
                    <p class="mensagem erro-mensagem">{erroEdicao}</p>
                {/if}

                <div class="modal-actions">
                    <button
                        type="button"
                        class="btn-cancelar"
                        onclick={fecharEdicao}
                    >
                        Cancelar
                    </button>

                    <button
                        type="submit"
                        class="btn-salvar"
                        disabled={salvando}
                    >
                        {salvando ? 'Salvando...' : 'Salvar alterações'}
                    </button>
                </div>
            </form>
        </div>
    </div>
{/if}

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

    /* Janela de edição */

    .modal-overlay {
        position: fixed;
        inset: 0;
        background-color: rgba(40, 25, 20, 0.6);
        display: flex;
        justify-content: center;
        align-items: center;
        padding: 20px;
        z-index: 1000;
    }

    .modal {
        background-color: var(--marfim);
        width: 100%;
        max-width: 650px;
        max-height: 90vh;
        overflow-y: auto;
        border-radius: 14px;
        padding: 30px;
        box-shadow: 0 10px 35px rgba(0, 0, 0, 0.2);
    }

    .modal-header {
        display: flex;
        justify-content: space-between;
        align-items: flex-start;
        border-bottom: 1px solid var(--borda);
        padding-bottom: 20px;
        margin-bottom: 25px;
    }

    .modal-header h2 {
        color: var(--marrom-cafe);
        font-size: 23px;
        margin-bottom: 6px;
    }

    .modal-header p {
        color: var(--marrom-suave);
        font-size: 14px;
    }

    .btn-fechar {
        background: none;
        border: none;
        color: var(--marrom-suave);
        font-size: 30px;
        cursor: pointer;
        line-height: 1;
    }

    .form-grid {
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 18px;
    }

    .form-group {
        display: flex;
        flex-direction: column;
        gap: 8px;
    }

    .form-group label {
        color: var(--marrom-cafe);
        font-size: 13px;
        font-weight: bold;
    }

    .form-group input,
    .form-group select {
        width: 100%;
        padding: 12px;
        border: 1px solid var(--borda);
        border-radius: 7px;
        background-color: white;
        color: var(--marrom-cafe);
        font-size: 14px;
        outline: none;
    }

    .form-group input:focus,
    .form-group select:focus {
        border-color: var(--rosa-antigo);
    }

    .modal-actions {
        display: flex;
        justify-content: flex-end;
        gap: 12px;
        margin-top: 28px;
        padding-top: 20px;
        border-top: 1px solid var(--borda);
    }

    .btn-cancelar,
    .btn-salvar {
        border: none;
        padding: 12px 18px;
        border-radius: 7px;
        font-size: 13px;
        font-weight: bold;
        cursor: pointer;
    }

    .btn-cancelar {
        background-color: var(--amarelo-creme);
        color: var(--marrom-cafe);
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

    .mensagem {
        margin-top: 18px;
        font-size: 13px;
        font-weight: bold;
    }

    .erro-mensagem {
        color: #B33A3A;
    }
</style>
