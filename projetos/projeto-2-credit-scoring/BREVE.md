# 💳 Projeto 2 — Credit Scoring com Deploy

> **Quando:** Meses 4–5 (Módulos 04 e 05) · **Alinhamento:** é o negócio da Neurotech (maior empresa de ML de Recife, marca B3)

## Objetivo

Construir um modelo de classificação de risco de crédito e colocá-lo em produção como API — cobrindo exatamente o ciclo que as vagas locais pedem.

## Fontes de dados (sugestões)

- German Credit (Kaggle)
- Home Credit Default Risk (Kaggle)
- Give Me Some Credit (Kaggle)

## Etapas

1. EDA e feature engineering
2. Modelos: regressão logística (baseline) → Random Forest/XGBoost
3. Validação cruzada + métricas: precisão, recall, F1, ROC-AUC (atenção a classes desbalanceadas)
4. Explicabilidade básica (feature importance / SHAP simples)
5. API com FastAPI (`/predict`)
6. Containerização com Docker

## Entregáveis

- [ ] Notebook de modelagem com decisões documentadas
- [ ] API funcionando com documentação automática (Swagger)
- [ ] Dockerfile
- [ ] README com arquitetura e resultados
