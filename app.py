import pandas as pd
from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app) 

try:
    alunos_df = pd.read_csv('data/alunos.csv')
    cursos_df = pd.read_csv('data/cursos.csv')
    matriculas_df = pd.read_csv('data/matriculas.csv')
except FileNotFoundError as e:
    print(f"Erro: Arquivo não encontrado. Verifique o caminho dos seus arquivos CSV. Detalhe: {e}")
    alunos_df = pd.DataFrame()
    cursos_df = pd.DataFrame()
    matriculas_df = pd.DataFrame()

@app.route('/api/alunos', methods=['GET'])
def get_alunos():
    alunos_json = alunos_df.to_dict(orient='records')
    return jsonify(alunos_json)

@app.route('/api/cursos', methods=['GET'])
def get_cursos():
    cursos_json = cursos_df.to_dict(orient='records')
    return jsonify(cursos_json)

@app.route('/api/matriculas', methods=['GET'])
def get_matriculas():
    matriculas_json = matriculas_df.to_dict(orient='records')
    return jsonify(matriculas_json)

if __name__ == '__main__':
    app.run(debug=True)