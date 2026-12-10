# Política de Segurança e Privacidade (LGPD) — Análise de Inscrições IFCE

## Controles implementados

- **Minimização de dados pessoais (LGPD):** os PDFs originais e os CSVs contendo nomes/protocolos ficam isolados em `dados/` e `resultados/`, bloqueados no `.gitignore`. Apenas gráficos gerados a partir de dados sintéticos ficam versionados em `docs/`.
- **Relatórios de validação sem PII:** `inscricoes/validacao.py` reporta exclusivamente contagens agregadas e métricas estruturais, nunca expondo nomes ou números de protocolo em logs/saídas.
- **Proteção contra CSV Formula Injection:** `inscricoes/armazenamento.py` (`sanitizar_para_csv`) neutraliza automaticamente células de texto iniciadas por `=`, `+`, `-`, `@`, `\t` ou `\r` antes da exportação para CSV, prevenindo execução indesejada de fórmulas ao abrir resultados no Excel ou LibreOffice Calc.
- **Execução reproduzível sem dados reais:** toda a suíte de testes (`pytest`) e o CI no GitHub Actions utilizam exclusivamente PDFs sintéticos gerados por `inscricoes/amostra.py`.
- **Atualização contínua de dependências:** Dependabot configurado em `.github/dependabot.yml` para monitoramento semanal de vulnerabilidades em pacotes Python e GitHub Actions.

## Como reportar problemas de segurança ou privacidade

Caso identifique qualquer vulnerabilidade ou exposição acidental de dados, abra uma issue privada ou entre em contato diretamente com o mantenedor pelo perfil GitHub (`@pedrombz`).
