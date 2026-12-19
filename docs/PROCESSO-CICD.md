# Processo CI/CD executado — Loja Virtual (simulação)

Data: 19/12/2026. Repositório público de simulação, sem dados reais.

## 1. Código
Loja fictícia Python/Flask: app/main.py, tests/test_app.py, Dockerfile, requirements.txt.

## 2. CI — integração contínua
Workflow .github/workflows/ci.yml: em PR e push na main, instala dependências, roda pytest e builda a imagem Docker. Falha em qualquer passo para o processo.
Execução real: CI run #1 verde em 32s — https://github.com/scopyon21/loja-virtual-cicd-simulacao/actions/runs/50503525821
Como conferir visualmente: aba Actions, check verde ao lado de CI; vermelho significa parar e corrigir antes de seguir.

## 3. CD — entrega contínua
Workflow .github/workflows/cd.yml: publica a imagem no GHCR, deploy simulado em staging, depois produção.
Execução real: CD run #1 verde em 57s — https://github.com/scopyon21/loja-virtual-cicd-simulacao/actions/runs/50503683420
Imagem publicada: https://github.com/scopyon21/loja-virtual-cicd-simulacao/pkgs/container/loja-virtual-cicd-simulacao
docker pull ghcr.io/scopyon21/loja-virtual-cicd-simulacao:latest

## 4. Aprovação manual (configurada)
Aprovação agora configurada: Required reviewers: scopyon21, salva em 19/12/2026 em Settings > Environments > production. Na primeira execução, produção rodou automaticamente porque ainda não havia revisores; com a trava, o job de produção aguarda aprovação manual — Continuous Delivery com trava.

## 5. Como repetir no seu código
1. Testes rodando local. 2. ci.yml na .github/workflows. 3. Dockerfile. 4. cd.yml com registry. 5. Environments staging/production com revisor. 6. Segredos só em GitHub Secrets, nunca no código.
