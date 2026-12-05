# Cloud Core Engine

Projeto configurado com GitHub Actions para compilação automatizada na nuvem.

## Estrutura
- `.github/workflows/build_cloud.yml`: Pipeline de CI/CD que compila o código automaticamente ao enviar alterações para a branch `main`.
- `core_engine.py`: Motor de processamento e telemetria assíncrona.
- `requirements.txt`: Dependências do projeto.

## Como usar no GitHub
1. Extraia este arquivo `.zip`.
2. Envie todos os arquivos (incluindo a pasta oculta `.github`) para um repositório no GitHub.
3. Acesse a aba **Actions** no seu repositório para acompanhar a compilação na nuvem e baixar o executável gerado em **Artifacts**.
