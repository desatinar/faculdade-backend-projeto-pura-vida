# Projeto: Alunos & Faculdade

## Descrição
Este é um projeto acadêmico simples para gerenciar e consultar dados relacionados a uma faculdade: alunos, cursos e matrículas. O backend é uma pequena aplicação em Flask que carrega os CSVs da pasta `data` e expõe endpoints REST para consumo por um frontend estático (`index.html`) ou por ferramentas de teste.

## Estrutura de Arquivos
- `app.py` - Aplicação Flask que carrega os CSVs e expõe endpoints JSON.
- `index.html` - Visualização estática que consome a API.
- `data/` - CSVs com os dados de entrada:
	- `alunos.csv`
	- `cursos.csv`
	- `matriculas.csv`
- `query.sql` - Consultas SQL de exemplo (para uso em SQLite, PostgreSQL etc.).
- `requirements.txt` - Dependências Python usadas pelo projeto.
- `setup.py` - Metadados do pacote (opcional).
- `README.md` - Esta documentação.

## Como Usar
## Pré-requisitos

- Python 3.10+ (recomendado). Se necessário, adapte para a versão instalada.
- pip
- Um terminal (Bash/PowerShell) no Windows está ok.

Recomenda-se usar um ambiente virtual para instalar dependências.

## Instalação (rápido)

No diretório do projeto, crie e ative um ambiente virtual e instale as dependências:

```bash
python -m venv venv
# Em Bash (Git Bash / WSL):
source venv/Scripts/activate
# Em PowerShell:
# .\venv\Scripts\Activate.ps1

pip install --upgrade pip
pip install -r requirements.txt
```

Observação: Em algumas instalações do Git Bash no Windows, a ativação pode exigir `source venv/bin/activate` dependendo do tipo do ambiente. Se houver problemas, ative o ambiente virtual pelo PowerShell ou CMD.

## Executando a aplicação

Você pode executar a aplicação Flask diretamente:

```bash
python app.py
```

Por padrão o Flask inicia em `http://127.0.0.1:5000` (porta 5000). A partir daí, você pode abrir `index.html` em um navegador ou consumir os endpoints da API.

## Endpoints da API

Os endpoints disponíveis (método GET) são:

- `/api/alunos` - retorna todos os alunos (JSON)
- `/api/cursos` - retorna todos os cursos (JSON)
- `/api/matriculas` - retorna todas as matrículas (JSON)

Exemplo de uso com curl:

```bash
curl http://127.0.0.1:5000/api/alunos
```

## Sobre os dados

Os CSVs em `data/` devem conter colunas compatíveis com as consultas usadas no `query.sql`. O script `app.py` tenta carregar os CSVs ao iniciar; caso os arquivos não sejam encontrados, ele gera DataFrames vazios e imprime uma mensagem de erro no terminal.

Se quiser carregar os dados em um banco SQL (por exemplo SQLite) para executar `query.sql`, um exemplo rápido em Python com pandas:

```python
import sqlite3
import pandas as pd

con = sqlite3.connect('faculdade.db')
pd.read_csv('data/alunos.csv').to_sql('alunos', con, if_exists='replace', index=False)
pd.read_csv('data/cursos.csv').to_sql('cursos', con, if_exists='replace', index=False)
pd.read_csv('data/matriculas.csv').to_sql('matriculas', con, if_exists='replace', index=False)
con.close()
```

Depois disso, abra `faculdade.db` com o cliente SQLite de sua preferência e execute as consultas em `query.sql`.

## Execução local do frontend

O arquivo `index.html` é uma página estática que consome os endpoints da API. Para evitar problemas de CORS ao abrir diretamente do sistema de arquivos, você pode servir a página por um servidor estático simples (opcional):

```bash
# Com Python 3.x no diretório do projeto
python -m http.server 8000
# Em seguida, abra http://127.0.0.1:8000/index.html
```

## Boas práticas e observações

- Verifique o encoding dos CSVs (UTF-8 recomendado) e os separadores (`,` ou `;`) caso leia os arquivos com erros.
- Os endpoints retornam exatamente o conteúdo dos CSVs convertidos para JSON; se quiser filtragens ou paginação, adicione lógica em `app.py`.

## Como contribuir

- Faça um fork e abra um pull request com uma descrição clara do que mudou.
- Para alterações no código Python, adicione pequenos testes ou verifique manualmente os endpoints.

## Contato

Se precisar de ajuda, abra uma issue no repositório com uma descrição do problema e passos para reproduzir.

---

Arquivo atualizado para fornecer instruções de instalação e execução da API e do frontend simples.

## Tecnologias Utilizadas
- CSV para armazenamento de dados.
- SQL para consultas.
- HTML/CSS para o frontend.