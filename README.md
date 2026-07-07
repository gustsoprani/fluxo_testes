Criação de um pipeline de Integração Contínua (CI)

Como executar o projeto localmente
1. Clone este repositório em sua máquina:
   "git clone https://github.com/gustsoprani/fluxo_CI"
2. Acesse a pasta do projeto:
   "cd ci_academy"
3. O arquivo "main.py" contém as funções base do projeto, que podem ser importadas e executadas em um interpretador Python.

Como rodar os testes localmente
1. Recomenda-se a criação de um ambiente virtual (opcional).
2. Instale as dependências executando:
   "pip install -r requirements.txt"
3. Execute a suíte de testes com o pytest:
   "pytest --verbose"

Como funciona o pipeline criado
O pipeline foi configurado no arquivo ".github/workflows/ci.yml" Ele opera da seguinte maneira:
- Gatilhos: É executado automaticamente sempre que ocorre um evento de "push" ou "pull_request" nas branches principais.
- Ambiente: Roda no runner "ubuntu-latest".
- Passos executados:
  1. Realiza o checkout do código ("actions/checkout@v4").
  2. Configura a versão 3.12 do Python ("actions/setup-python@v5").
  3. Instala as dependências listadas no "requirements.txt".
  4. Executa os testes automatizados utilizando o comando "pytest --verbose".

