
<script lang="ts">
    import '../app.css';
    import favicon from '#lib/assets/favicon.svg';
    import type { LayoutProps } from './$types';
    import { page } from '$app/state';

    let { children }: LayoutProps = $props();
</script>

<svelte:head>
    <title>Biblioteca São Pedro</title>
    <link rel="icon" href={favicon} />
    <meta
        name="description"
        content="Sistema de gerenciamento da Biblioteca São Pedro"
    />
</svelte:head>

<div class="layout">
    <aside class="sidebar">
        <div class="logo">
            <h2>Biblioteca</h2>
            <span>São Pedro</span>
        </div>

        <nav>
            <p class="menu-title">MENU PRINCIPAL</p>

            <a href="/" class:active={page.url.pathname === '/'}>
                Início
            </a>

            <a href="/acervo" class:active={page.url.pathname.startsWith('/acervo')}>
                Acervo
            </a>

            <a href="/cadastro" class:active={page.url.pathname.startsWith('/cadastro')}>
                Cadastrar livro
            </a>

            <a href="/vendas" class:active={page.url.pathname.startsWith('/vendas')}>
                Vendas
            </a>

            <a href="/relatorios" class:active={page.url.pathname.startsWith('/relatorios')}>
                Relatórios
            </a>
        </nav>
    </aside>

    <main class="content">
        {@render children()}
    </main>
</div>

<style>
    .layout {
        min-height: 100vh;
        display: flex;
    }

    .sidebar {
        width: 205px;
        min-width: 205px;
        min-height: 100vh;
        background-color: var(--marrom-cafe);
        color: var(--marfim);
        padding: 30px 20px;
        position: sticky;
        top: 0;
        height: 100vh;
    }

    .logo {
        margin-bottom: 45px;
    }

    .logo h2 {
        font-size: 24px;
    }

    .logo span {
        color: var(--rosa-claro);
        font-size: 14px;
    }

    .menu-title {
        color: var(--rosa-claro);
        font-size: 12px;
        font-weight: bold;
        margin-bottom: 18px;
    }

    nav {
        display: flex;
        flex-direction: column;
        gap: 12px;
    }

    nav a {
        display: block;
        padding: 12px 14px;
        border-radius: 8px;
        text-decoration: none;
        color: var(--marfim);
        font-size: 14px;
        transition: background-color 0.2s ease;
    }

    nav a.active {
        background-color: var(--rosa-antigo);
        color: var(--marfim);
        font-weight: bold;
    }

    nav a:hover {
        background-color: var(--marrom-suave);
    }

    .content {
        flex: 1;
        min-width: 0;
        padding: 40px;
    }
</style>
