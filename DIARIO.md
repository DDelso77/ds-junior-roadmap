# 📔 Diário de Estudos

> Registro de cada sessão de estudo. Ao final de cada sessão, diga ao assistente o que você estudou e ele registrará aqui no formato abaixo.

---

## 📋 Modelo de registro

```
## AAAA-MM-DD — Módulo XX: Tópico estudado

- **Duração:** Xh
- **O que estudei:** ...
- **O que pratiquei:** ... (exercícios, códigos)
- **Dúvidas que surgiram:** ...
- **Próximo passo:** ...
```

---

## Registros

_(as sessões aparecem da mais recente para a mais antiga)_

---

## 2026-11-27 — Módulo 01: Pares 1–5 da trilha (primeiros programas, variáveis, f-strings, operadores)

- **Duração:** estudo fragmentado nos intervalos do dia (método: consistência > cronômetro) — estimativa por conteúdo, ~25–30 min por par: **≈1h25**
- **O que estudei:**
  - Motivação e estrutura do curso (TWP000) e verificação do ambiente (TWP010)
  - Hello world: erros clássicos de sintaxe documentados um a um (maiúsculas, aspas, parênteses)
  - Variáveis + f-strings, incluindo quebra de linha (`\n`) e formatação monetária (`:.2f`)
  - Operadores relacionais e lógicos, com método "preveja a saída" no papel antes de rodar
  - Curiosidade estudada por conta própria: Zen of Python (`import this`) — tradução completa registrada
- **Arquivos criados em `exercicios/`:** `1.3_Alô_mundo.py`, `1.4_minhas-variaveis.py`, `1.5_f_string.py`, `1.5_operadores_relacionais.py`
- **Revisão do assistente (mentoria):**
  - ✅ 3 de 5 previsões de saída corretas de primeira
  - 🔍 2 previsões incorretas identificadas (`and` com valor False) → correção explicada na conversa
  - 🔧 Ajuste conceitual: espaço entre `print` e `(` não gera erro de sintaxe; `print` é função embutida (builtin), não palavra reservada
- **Dúvidas que surgiram:** nenhuma pendente — as 3 correções de lógica/condições compostas foram feitas e validadas ✓ (aprendeu também a salvar arquivo antes de conferir 😉)
- **Próximo passo:** pares 6–8 (tipagem dinâmica/forte, teste de mesa + entrada de dados, Lista I do curso)

**🏆 Conquista desta sessão:** primeiros 4 programas Python escritos e documentados!

---

## 2026-11-27 — Módulo 01: Configuração de ambiente — Python no PATH

- **Duração:** ~30 min (estimado — me corrija se estiver errado)
- **O que estudei:** o que é o PATH e como verificar se o Python foi adicionado corretamente nele
- **Comandos que aprendi:**
  - `where.exe python` → lista os python.exe encontrados no PATH
  - `python --version` / `py --version` → confirma que o Python responde
  - `pip --version` → confirma que o instalador de pacotes funciona
  - `python -c "import sys; print(sys.executable)"` → revela qual instalação está sendo usada
- **O que pratiquei:** rodei todas as verificações no meu computador — Python 3.14.6, pip 26.1.2 e py launcher estão no PATH e funcionando ✓
- **Descobertas:**
  - O Windows também tem um "atalho" do Python em `WindowsApps` (loja) — bom saber que existe
  - Conceito × ferramenta: a lógica de programação não envelhece; o que envelhece são interfaces e ferramentas — por isso o curso de 2016 continua válido para a base
- **Dúvidas que surgiram:** nenhuma pendente
- **Próximo passo:** iniciar a trilha — pares 1 a 3 (apresentação, instalação/verificação, hello world interativo)

**🏆 Conquista desta sessão:** primeira sessão registrada + repositório da jornada criado no GitHub!
