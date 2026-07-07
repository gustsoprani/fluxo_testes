Criação de um pipeline de Integração Contínua com testes automatizados (CI)

Como rodar os testes localmente e instalar as dependencias:
1. Recomenda-se a criação de um ambiente virtual (opcional).
2. Instale as dependências executando:
   "pip install -r requirements.txt"
3. Execute a suíte de testes com o pytest:
   "pytest --verbose --cov=src --cov-report=term-missing --cov-fail-under=70"

Como interpretar os resultados da aba Actions:
Após cada push ou pull_request:
1. Abra a aba "Actions" na página inicial do repositório
2. Clique no workflow mais recente
3. Observe o icone do status, verde para sucesso e vermelho para falha

Os testes estão cobrindo 100% do projeto