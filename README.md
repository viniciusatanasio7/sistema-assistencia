Sistema de Assistência Técnica

Sistema web simples para gerenciamento de serviços de assistência técnica, desenvolvido com Flask e SQLite. Projeto criado para compor portfólio de desenvolvedor Python júnior.

---------- Funcionalidades ----------

Cadastro, edição e exclusão de clientes e equipamentos.

Abertura e acompanhamento de ordens de serviço.

Registro de defeitos, diagnósticos e atualização de status.

Consulta do histórico de serviços por cliente.

Painel inicial com resumo das informações.

---------- Tecnologias ----------

Python 3

Flask

Flask-SQLAlchemy

SQLite

Bootstrap 5

HTML, CSS e JavaScript

---------- Como rodar ----------

Clone o repositório:

git clone https://github.com/viniciusatanasio7/sistema-assistencia.git

Entre na pasta do projeto:

cd sistema-assistencia

Crie e ative o ambiente virtual:

Usando Windows: Crie o ambiente virtual com o comando "py -m venv venv", depois ative com o comando "venv\Scripts\activate"

Usando Linux/macOS: Crie o ambiente virtual com o comando "python3 -m venv venv", depois ative com o comando "source venv/bin/activate"

Instale as dependências:

pip install -r requirements.txt

Execute o projeto:

python run.py

Acesse pelo navegador:

http://localhost:5000

O banco de dados é criado automaticamente na primeira execução.

---------- Como testar ----------

Cadastre alguns clientes.

Cadastre equipamentos vinculados aos clientes.

Abra ordens de serviço selecionando os equipamentos.

Atualize o status, diagnóstico e valor das ordens.

Consulte o histórico de serviços no detalhe do cliente.

Verifique o resumo no painel inicial.