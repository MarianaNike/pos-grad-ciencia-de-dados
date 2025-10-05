# Pós-Graduação em Ciência de Dados

Repositório pessoal para armazenar projetos, exercícios e notebooks da minha Pós-Graduação em Ciência de Dados.

Curso: Pós-Graduação em Ciência de Dados — Data Science Academy
Grade do curso e conteúdo: https://www.datascienceacademy.com.br/bundle/pos-graduacao-em-ciencia-de-dados

## Estrutura sugerida

- notebooks/      - Jupyter notebooks por disciplina/projeto
- data/           - Dados brutos e processados (não commitar dados sensíveis)
- projects/       - Projetos acadêmicos e trabalhos finais
- exercises/      - Exercícios e listas de exercícios
- docs/           - Documentação adicional, resumos, referências

## Como usar

1. Clone este repositório (após criar o repositório remoto no GitHub):

   git clone https://github.com/<seu-usuario>/<seu-repositorio>.git

2. Crie e ative um ambiente virtual (recomendado):

   python -m venv .venv
   .\\.venv\\Scripts\\Activate.ps1
   pip install -r requirements.txt

3. Organização de notebooks: usar nomes com prefixo `YYYYMMDD_disciplina_tema.ipynb` para facilitar ordenação.

## Como publicar este repositório no GitHub (PowerShell)

1. Crie um repositório no GitHub pelo site: https://github.com/new (escolha nome e visibilidade).

2. No seu terminal PowerShell, execute os comandos abaixo na pasta do projeto:

```powershell
cd C:\\Users\\Public\\pos-grad-ciencia-de-dados
git remote add origin https://github.com/<seu-usuario>/<seu-repositorio>.git
git branch -M main
git push -u origin main
```

3. Após o push, atualize o `README.md` no GitHub ou continue trabalhando localmente e fazendo commits regulares.

## Grade do curso (referência)

Você pode ver a grade e os conteúdos do curso neste link:
https://www.datascienceacademy.com.br/bundle/pos-graduacao-em-ciencia-de-dados

Adapte este repositório organizando pastas por disciplina ou semestre conforme preferir.

## Contribuindo

- Crie uma branch com o seu nome/tema.
- Faça commits descritivos.
- Abra Pull Requests para revisão, se desejar.

## Licença

MIT License
