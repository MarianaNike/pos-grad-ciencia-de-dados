# Arquitetura do Sistema: Pipeline de Ciência de Dados com CI

Este documento descreve a arquitetura do mini projeto de Ciência de Dados focado em garantir a qualidade do código e execução de testes automatizados via Continuous Integration (CI).

## Estrutura de Diretórios e Arquivos

A estrutura do projeto foi pensada para separar responsabilidades de forma clara:

- **`data/`**: Diretório para armazenar os dados utilizados no projeto.
  - **`raw/`**: Dados originais, imutáveis.
  - **`processed/`**: Dados após limpeza e transformações.
- **`src/`**: Diretório principal contendo o código fonte do projeto.
  - **`processamento.py`**: Módulo responsável pelas funções de processamento de dados (limpeza e transformação).
- **`tests/`**: Diretório contendo os testes automatizados.
  - **`test_processamento.py`**: Testes unitários para validar as funções de processamento de dados.
- **`.github/workflows/`**: Diretório que armazena os pipelines do GitHub Actions.
  - **`ci.yml`**: Workflow de Continuous Integration, configurado para disparar a cada push na branch `main`. Este workflow:
    1. Prepara o contêiner virtual e baixa o código.
    2. Instala as dependências (`requirements.txt`).
    3. Executa ferramentas de lint (ex: `flake8`) para validar a qualidade do código.
    4. Executa a suíte de testes unitários (`python -m unittest`).
- **`requirements.txt`**: Lista das bibliotecas Python necessárias para executar o projeto e os testes.
- **`README.md`**: Instruções e resumo sobre como configurar e rodar o projeto localmente.

## Fluxo de Integração Contínua (CI)

Sempre que houver um `push` ou `pull request` para a branch `main`:
1. Um ambiente virtual é provisionado.
2. As dependências listadas em `requirements.txt` são instaladas.
3. O código é validado garantindo que não há erros de sintaxe ou más práticas.
4. Os testes unitários definidos na pasta `tests` são executados, prevenindo que novas alterações quebrem funcionalidades já implementadas.
