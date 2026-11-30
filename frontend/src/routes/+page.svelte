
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

            <a href="/"class="active">Início</a>
			<a href="/acervo">Acervo</a>
			<a href="/cadastro">Cadastrar livro</a>
			<a href="/vendas">Vendas</a>
			<a href="/relatorios">Relatórios</a>
        </nav>
    </aside>
    <main class="content">
        <header class="page-header">
            <div>
                <h1>Painel inicial</h1>
                <p>Bem-vindo à Biblioteca São Pedro!</p>
            </div>
        </header>
        <section class="dashboard-cards">
            <div class="card">
                <span> Total de livros</span>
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
    padding: 40px;
}
.content h1 {
    margin-bottom: 12px;
}
.page-header{
    padding-bottom: 20;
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
    grid-template-columns: repeat(3,1fr);
    gap: 20px;
}
.card{
    background-color: var(--marfim);
    padding: 25px;
    border-radius: 12px;
    border: 1px solid var(--borda);
}
.card span{
    color: var(--marrom-suave);
    font-size: 14px;
}
.card h2{
    font-size: 30px;
    margin: 15px 0 8px;
    color: var(--marrom-cafe);
}
.card p{
    font-size: 13px;
    color: var(--marrom-suave);
}
.card{
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}
.card:hover{
    transform: translateY(-4px);
    box-shadow: 0 5px 15px rgba(89, 59, 50, 0.12);
}
.recent-activities{
    margin-top: 35px;
}
.recent-activities h2{
    font-size: 22px;
    margin-bottom: 8px;
}
.recent-activities > p{
    color:var(--marrom-suave);
    font-size: 14px;
    margin-bottom: 20px;
}
.activity{
    display: flex;
    justify-content: space-between;
    align-items: center;
    background-color: var(--marfim);
    border: 1px solidvar(--borda);
    border-radius: 10px;
    padding: 18px 22px;
    margin-bottom: 12px;
}
.activity h3{
    font-size: 16px;
    margin-bottom: 5px;
}
.activity p{
    color: var(--marrom-suave);
    font-size: 13px;
}
.activity span{
    color: var(--rosa-antigo);
    font-size: 12px;
    font-weight: bold;
}
</style>
