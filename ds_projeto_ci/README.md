# Mini Projeto de Ciência de Dados com CI

Projeto de demonstração contendo um workflow básico de Integração Contínua (CI) visando a validação de código e execução de testes automatizados para projetos de Ciência de Dados.

## Como Executar Localmente

### 1. Instalar as dependências

Certifique-se de estar usando um ambiente virtual e execute:
```bash
pip install -r requirements.txt
```

### 2. Rodar os testes unitários

A suíte de testes pode ser executada com o módulo padrão do Python pela raiz do repositório:
```bash
python -m unittest discover -s tests
```

### 3. Verificar qualidade do código
Você pode utilizar o flake8 para validar aderência a PEP-8 e encontrar problemas no código:
```bash
flake8 src tests
```

Para mais detalhes sobre a arquitetura do projeto e organização das pastas, consulte o arquivo [arquitetura.md](./arquitetura.md).
