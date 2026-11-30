
<svelte:head>
	<title>Biblioteca São Pedro</title>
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
            <p class="menu-title">MENU PRINCIAL</p>

            <a href="/">Início</a>
			<a href="/acervo">Acervo</a>
			<a href="/cadastro">Cadastrar livro</a>
			<a href="/vendas">Vendas</a>
			<a href="/relatorios">Relatórios</a>
        </nav>
    </aside>
    <main class="content">
        <h1>Bem-vindo á Biblioteca São Pedro</h1>
        <p>Gerencie seu acervo de livros em um só lugar.</p>
    </main>     
</div>

<style>
.layout {
    min-height: 100vh;
    display: flex;
}
.sidebar {
    width: 205px;
    background-color: var(--marrom-cafe);
    color: var(--marfim);
    padding: 30px 20px;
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
    color: var(--marfim);
    text-decoration: none;
    padding: 12px;
    border-radius: 8px;
}
nav a:hover {
    background-color: var(--marrom-suave);
}
.content {
    flex: 1;
    padding: 40px;
}
.content h1 {
    margin-bottom: 12px;
}
</style>
