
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

    <section class="report-cards">

        <div class="report-card">
            <span>Livros com estoque baixo</span>
            <h2>08</h2>
            <p>Livros com 2 ou menos unidades.</p>
        </div>

        <div class="report-card">
            <span>Gêneros cadastrados</span>
            <h2>08</h2>
            <p>Categorias disponíveis no sistema.</p>
        </div>

        <div class="report-card">
            <span>Valor total do acervo</span>
            <h2>R$ 12.500,00</h2>
            <p>Valor estimado dos exemplares em estoque.</p>
        </div>

    </section>

    <section class="report-container">
        <div class="report-header">
            <h2>Livros por gênero</h2>
            <p>Distribuição dos livros cadastrados por categoria.</p>
        </div>

        <div class="genre-list">

            <div class="genre-item">
                <span>Romance</span>
                <strong>25 livros</strong>
            </div>

            <div class="genre-item">
                <span>Ficção</span>
                <strong>18 livros</strong>
            </div>

            <div class="genre-item">
                <span>Cordel</span>
                <strong>12 livros</strong>
            </div>

            <div class="genre-item">
                <span>Poesia</span>
                <strong>15 livros</strong>
            </div>

            <div class="genre-item">
                <span>Didático</span>
                <strong>20 livros</strong>
            </div>

            <div class="genre-item">
                <span>Infantil</span>
                <strong>16 livros</strong>
            </div>

            <div class="genre-item">
                <span>Biografia</span>
                <strong>8 livros</strong>
            </div>

            <div class="genre-item">
                <span>Outros</span>
                <strong>6 livros</strong>
            </div>

        </div>
    </section>

    <section class="report-container">
        <div class="report-header">
            <h2>Estoque baixo</h2>
            <p>Livros que precisam de reposição no acervo.</p>
        </div>

        <div class="stock-warning">
            <div>
                <h3>Exemplo de livro</h3>
                <p>Código: 001</p>
            </div>

            <span>02 unidades</span>
        </div>

        <div class="stock-warning">
            <div>
                <h3>Outro exemplo</h3>
                <p>Código: 002</p>
            </div>

            <span>01 unidade</span>
        </div>

    </section>

</main>

<style>
.relatorios {
    width: 100%;
    max-width: 1200px;
    margin: 0 auto;
}
.page-header{
    padding-bottom: 20px;
    border-bottom: 1px solid var(--borda);
    margin-bottom: 30px;
}
.page-header h1{
    font-size: 30px;
    margin-bottom: 8px;
}
.page-header p{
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
    transition: transform 0.2s ease,box-shadow 0.2s ease;
}
.report-card:hover{
    transform: translateY(-4px);
    box-shadow: 0 5px 15px rgba(89, 59, 50, 0.12);
}
.report-card span{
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
.report-header{
    padding-bottom: 18px;
    border-bottom: 21px;
    margin-bottom: 8px;
}
.report-header p {
    color: var(--marrom-suave);
    font-size: 14px;
}
.genre-list {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
}
.genre-item {
    display: flex;
    justify-content: space-between;
    align-items: center;
    background-color: var(--amarelo-creme);
    padding: 15px;
    border-radius: 8px;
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
    display: felx;
    justify-content: space-between;
    align-items: center;
    background-color: var(--amarelo-creme);
    border: 1px solid var(--borda);
    border-radius: 8px;
    padding: 16px 20px;
    margin-bottom: 12px;
}
.stock-warning h3 {
    color: var(--marrom-suave);
    font-size: 13px;
}
.stock-warning > span{
    color: var(--rosa-antigo);    
    font-size: 13px;
    font-weight: bold;
}
</style>
