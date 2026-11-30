
<script>
    import { onMount } from 'svelte';

    /** @type {string[]} */let generos = $state([]);

/** @type {string[]} */let estados = $state([]);

    let carregandoOpcoes = $state(true);
    let erroOpcoes = $state('');
    let mensagem = $state('');
    let erroCadastro = $state('');

    onMount(async () => {
        try {
            const resposta = await fetch(
                'http://127.0.0.1:5000/opcoes'
            );

            if (!resposta.ok) {
                throw new Error('Erro ao buscar opções.');
            }

            const opcoes = await resposta.json();

            generos = opcoes.generos;
            estados = opcoes.estados;

        } catch (erro) {
            erroOpcoes = 'Não foi possível carregar as opções do cadastro.';
        } finally {
            carregandoOpcoes = false;
        }
    });
    /** @param {SubmitEvent} event */
    async function cadastrarLivro(event) {
    event.preventDefault();

    mensagem = '';
    erroCadastro = '';

    const formulario = event.currentTarget;
    if (!(formulario instanceof HTMLFormElement)) {
    return;}
    const dadosFormulario = new FormData(formulario);

    const novoLivro = {
        titulo: String(dadosFormulario.get('titulo') || '').trim(),
        autor: String(dadosFormulario.get('autor') || '').trim(),
        isbn: String(dadosFormulario.get('isbn') || '').trim(),
        genero: String(dadosFormulario.get('genero') || ''),
        estado: String(dadosFormulario.get('estado') || ''),
        preco: String(dadosFormulario.get('preco') || ''),
        quantidade: String(dadosFormulario.get('quantidade') || '')
    };

        try {
            const resposta = await fetch(
                'http://127.0.0.1:5000/livros',
                {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json'
                    },
                    body: JSON.stringify(novoLivro)
                }
            );

            const resultado = await resposta.json();

            if (!resposta.ok) {
                throw new Error(resultado.erro || 'Não foi possível cadastrar o livro.');
            }

            mensagem = resultado.mensagem;
            formulario.reset();

        } catch (erro) {
        if (erro instanceof Error) {
            erroCadastro = erro.message;
        } else {
            erroCadastro = 'Ocorreu um erro ao cadastrar o livro.';
        }
        }
    }
</script>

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

        {#if carregandoOpcoes}
            <p class="mensagem">Carregando opções do cadastro...</p>
        {:else if erroOpcoes}
            <p class="mensagem erro">{erroOpcoes}</p>
        {/if}

        {#if mensagem}
            <p class="mensagem sucesso">{mensagem}</p>
        {/if}

        {#if erroCadastro}
            <p class="mensagem erro">{erroCadastro}</p>
        {/if}

        <form onsubmit={cadastrarLivro}>
            <div class="form-grid">

                <div class="form-group">
                    <label for="titulo">Título do livro</label>
                    <input
                        type="text"
                        id="titulo"
                        name="titulo"
                        placeholder="Digite o título do livro"
                        required
                    />
                </div>

                <div class="form-group">
                    <label for="autor">Autor</label>
                    <input
                        type="text"
                        id="autor"
                        name="autor"
                        placeholder="Digite o nome do autor"
                        required
                    />
                </div>

                <div class="form-group">
                    <label for="isbn">ISBN</label>
                    <input
                        type="text"
                        id="isbn"
                        name="isbn"
                        placeholder="Digite os 13 números do ISBN"
                        maxlength="13"
                        minlength="13"
                        pattern="[0-9]{13}"
                        required
                    />
                </div>

                <div class="form-group">
                    <label for="genero">Gênero</label>
                    <select
                        id="genero"
                        name="genero"
                        required
                        disabled={carregandoOpcoes || !!erroOpcoes}
                    >
                        <option value="">Selecione o gênero</option>

                        {#each generos as genero}
                            <option value={genero}>{genero}</option>
                        {/each}
                    </select>
                </div>

                <div class="form-group">
                    <label for="estado">Estado de conservação</label>
                    <select
                        id="estado"
                        name="estado"
                        required
                        disabled={carregandoOpcoes || !!erroOpcoes}
                    >
                        <option value="">Selecione o estado</option>

                        {#each estados as estado}
                            <option value={estado}>{estado}</option>
                        {/each}
                    </select>
                </div>

                <div class="form-group">
                    <label for="preco">Preço (R$)</label>
                    <input
                        type="number"
                        id="preco"
                        name="preco"
                        placeholder="Ex: 35.00"
                        min="0.01"
                        step="0.01"
                        required
                    />
                </div>

                <div class="form-group">
                    <label for="quantidade">Quantidade em estoque</label>
                    <input
                        type="number"
                        id="quantidade"
                        name="quantidade"
                        placeholder="Ex: 10"
                        min="0"
                        step="1"
                        required
                    />
                </div>

            </div>

            <div class="form-actions">
                <button type="reset" class="btn-limpar">
                    Limpar formulário
                </button>

                <button
                    type="submit"
                    class="btn-salvar"
                    disabled={carregandoOpcoes || !!erroOpcoes}
                >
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

    .btn-salvar:disabled {
        opacity: 0.5;
        cursor: not-allowed;
    }

    .mensagem {
        padding: 12px 15px;
        border-radius: 8px;
        margin-bottom: 20px;
        font-size: 14px;
    }

    .sucesso {
        background-color: #e2f2e5;
        color: #28633b;
    }

    .erro {
        background-color: #f9e3e3;
        color: #a12d2d;
    }
</style>
