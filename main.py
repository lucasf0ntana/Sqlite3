from flask import Flask, request, render_template
import dados

biblioteca = dados.carregar_do_arquivo()

app = Flask(__name__)

@app.route('/', methods=['GET'])
def home():
    return render_template('index.html', biblioteca=biblioteca)

@app.route("/api/livros", methods=['GET', 'POST'])
@app.route("/api/livros/<isbn>", methods=['GET', 'DELETE', 'PUT'])
def livros_func(isbn=None):
    if request.method == 'GET':
        if isbn:
            resultados = [l for l in biblioteca if isbn == l['isbn']]
            if resultados:
                return resultados
            else:
                return "Nenhum livro encontrado"
            
        return biblioteca
        
    elif request.method == 'POST':
        novo_livro = request.get_json()
        biblioteca.append(novo_livro)
        dados.salvar_no_arquivo(biblioteca)
        return "Livro salvo", 201

    elif request.method == 'DELETE':
        if isbn:
            for l in biblioteca:
                if isbn == l['isbn']:
                    biblioteca.remove(l)
                    dados.salvar_no_arquivo(biblioteca)
                    return "livro apagado"
            else:
                return "Nenhum livro encontrado"
        else:
            return "Solicitação Inválida"
    
    elif request.method == 'PUT':
        dados_atualizados = request.get_json()
        
        for livro in biblioteca:
            if livro['isbn'] == isbn:
                livro.update(dados_atualizados)
                dados.salvar_no_arquivo(biblioteca)
                return "Livro atualizado com sucesso"
                
        return {"erro": "Nenhum livro encontrado"}, 404
        

if __name__ == '__main__':
    app.run(debug=True)