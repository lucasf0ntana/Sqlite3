import sqlite3

def conectar_banco():
    conexao = sqlite3.connect('database.db')
    editor = conexao.cursor()

    editor.execute("""
        CREATE TABLE IF NOT EXISTS livros(
        isbn TEXT PRIMARY KEY,
        titulo TEXT,
        autor TEXT,
        genero TEXT,
        ano_publicacao TEXT,
        editora TEXT,
        paginas INT,
        status TEXT,
        localizacao TEXT);
    """)

    conexao.commit()
    return conexao

def registrar_item(isbn, titulo, autor, genero, ano_publicacao, editora, paginas, status, localizacao):
    conexao = conectar_banco()
    editor = conexao.cursor()
    editor.execute("""
        INSERT OR REPLACE INTO livrosAtualizados (isbn, titulo, autor, genero, ano_publicacao, editora, paginas, status, localizacao)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (isbn, titulo, autor, genero, ano_publicacao, editora, paginas, status, localizacao))

    conexao.commit()
    conexao.close()
    renderizar_biblioteca()

def modificar_item(titulo, autor, genero, ano_publicacao, editora, paginas, status, localizacao, isbn):
    conexao = conectar_banco()
    editor = conexao.cursor()
    editor.execute("""
        UPDATE livrosAtualizados
        SET titulo = ?,
            autor = ?,
            genero = ?,
            ano_publicacao = ?,
            editora = ?,
            paginas = ?,
            status = ?,
            localizacao = ?
        WHERE isbn = ?
    """, (titulo, autor, genero, ano_publicacao, editora, paginas, status, localizacao, isbn))
    conexao.commit()
    conexao.close()
    renderizar_biblioteca()

def remover_item(isbn):
    conexao = conectar_banco()
    editor = conexao.cursor()
    editor.execute('DELETE FROM livrosAtualizados WHERE isbn = ?', (isbn,))
    print(f"Livro com ISBN {isbn} foi deletado com sucesso")
    conexao.commit()
    conexao.close()

def exibir_todos():
    conexao = conectar_banco()
    editor = conexao.cursor()
    editor.execute('SELECT * FROM livrosAtualizados')
    dados_obtidos = editor.fetchall()

    print(dados_obtidos)

    conexao.close()

def tela_edicao():
    isbn = input("Digite o ISBN do livro que deseja atualizar: ").strip()

    titulo = input("Título: ").strip()
    autor = input("Autor: ").strip()
    genero = input("Gênero: ").strip()
    ano_publicacao = input("Ano de Publicação: ").strip()
    editora = input("Editora: ").strip()
    paginas = input("Páginas: ").strip()
    status = input("Status: ").strip()
    localizacao = input("Localização: ").strip()

    alterar_registro(titulo, autor, genero, ano_publicacao, editora, paginas, status, localizacao, isbn)
   
    print("Livro atualizado")

def tela_cadastro():
    isbn = input("Digite o ISBN: ").strip()
    titulo = input("Título: ").strip()
    autor = input("Autor: ").strip()
    genero = input("Gênero: ").strip()
    ano_publicacao = input("Ano de Publicação: ").strip()
    editora = input("Editora: ").strip()
    paginas = input("Páginas: ").strip()
    status = input("Status: ").strip()
    localizacao = input("Localização: ").strip()

    gravar_em_disco(isbn, titulo, autor, genero, ano_publicacao, editora, paginas, status, localizacao)

def tela_exclusao():
    isbn = input("Digite o isbn: ").strip()
    remover_registro(isbn)
