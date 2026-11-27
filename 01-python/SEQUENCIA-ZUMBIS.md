# 🎬 Trilha Teoria + Prática — Python para Zumbis (arquivo único)

> **Playlist oficial:** https://www.youtube.com/playlist?list=PLUukMN0DTKCtbzhbYe2jdF4cr8MOWClXc
> **Listas oficiais de exercícios (PPZ):** https://github.com/fmasanori/PPZ
> **BeeCrowd:** https://www.beecrowd.com.br (se um link mudar, procure pelo número do problema no site)
>
> ## Como funciona esta trilha
> 1. **Cada vídeo é seguido de sua prática** (💻). Faça o par completo antes de descer para o próximo.
> 2. Vídeos que "resolvem listas" funcionam ao contrário: **você tenta a lista PRIMEIRO** (📝), depois assiste o vídeo conferindo suas soluções.
> 3. Marque `[x]` somente no par completo (vídeo + prática).
> 4. Salve tudo em `exercicios/` (ex.: `exercicios/ppz-lista-1/`, `exercicios/beecrowd/`).
> 5. Interface diferente no vídeo? Pare e pergunte ao assistente — conceito você copia, interface você adapta.

---

## 📆 Semana 1 — 🌱 Primeiros passos (vídeos 1–8)

- [ ] **1.** 🎥 [TWP000 — Apresentação e Motivação](https://youtu.be/YO58tXerKDc) · 3:44
  - 💻 Apenas prepare o terreno:abra a playlist, veja a estrutura do curso, garanta que consegue abrir o VS Code.

- [ ] **2.** 🎥 [TWP010 — Instalando o Python](https://youtu.be/HMeshqR0QEY) · 1:15
  - 💻 **Prática:** abra o terminal e confirme `python --version` (seu Python é mais novo que o do vídeo — normal!).

- [ ] **3.** 🎥 [TWP020 — Hello World Interativo](https://youtu.be/i30_y97aktQ) · 8:11
  - 💻 **Prática:** rode `print("Olá, mundo!")` no interpretador interativo E dentro de um arquivo `.py` no VS Code (ex.: `exercicios/hello.py`).

- [ ] **4.** 🎥 [TWP030 — Declarando nossas primeiras variáveis](https://youtu.be/qHx8SRYqW2E) · 7:16
  - 💻 **Prática:** crie `exercicios/minhas-variaveis.py`: nome, idade e meta de estudo → `print(f"Meu nome é {nome}, tenho {idade} anos")`.
  - 🌐 [BeeCrowd 1001 — A+B](https://www.beecrowd.com.br/judge/pt/problems/view/1001): leia dois números e some.

- [ ] **5.** 🎥 [TWP040 — Operadores relacionais e lógicos](https://youtu.be/pDi5VtF9TfA) · 4:31
  - 💻 **Prática (preveja a saída!):** escreva 6 comparações no interpretador (`3 > 2`, `10 == 10`, `5 != 5 and True`...) — **antes de rodar, chute o resultado no papel**. Depois confira.

- [ ] **6.** 🎥 [TWP050 — Tipagem dinâmica e forte](https://youtu.be/Az0ri1W2Ygc) · 3:40
  - 💻 **Prática:** use `type()` em `"2"`, `2`, `2.0`, `True` — e teste `"2" + 2` para ver o erro de tipagem forte.

- [ ] **7.** 🎥 [TWP060 — Teste de Mesa e Entrada de Dados](https://youtu.be/mZt2oBlk7OY) · 8:09
  - 💻 **Prática:** programa que pergunta nome e idade com `input()` e responde o ano de nascimento (testa a mesa no papel antes).
  - 🌐 [BeeCrowd 1002 — Área do círculo](https://www.beecrowd.com.br/judge/pt/problems/view/1002): entrada + cálculo.

- [ ] **8.** 🎥 [TWP070 — Comentários e resolução da Lista I](https://youtu.be/IZwUmam6K5c) · 7:32
  - 📝 **ANTES de assistir:** baixe a **Lista I** (no repositório [PPZ](https://github.com/fmasanori/PPZ), arquivo `Lista I.zip`) e resolva o máximo que conseguir sozinho.
  - 💻 Depois assista o vídeo **conferindo** suas soluções e corrija o que errou.

**🎯 Marco da semana 1:** Lista I resolvida + 2 exercícios BeeCrowd + tudo salvo em `exercicios/`.

---

## 📆 Semana 2 — 🔀 Decisões (vídeos 9–17)

- [ ] **9.** 🎥 [TWP100 — Condições: o maior de dois inteiros](https://youtu.be/1V2K19atNbg) · 1:24
  - 💻 **Prática:** `if idade >= 18: print("Adulto")` — teste com idades diferentes.

- [ ] **10.** 🎥 [TWP105 — Maior de dois números, comentado](https://youtu.be/ynqoFmPtNwg) · 2:24
  - 💻 **Prática:** reescreva o programa do vídeo **sem olhar**, depois compare com o seu.

- [ ] **11.** 🎥 [TWP110 — Condições complementares (else)](https://youtu.be/edeDmCN9_oA) · 1:38
  - 💻 **Prática:** adicione o `else` ao exercício anterior ("Maior de idade / Menor de idade").

- [ ] **12.** 🎥 [TWP115 — Condições complementares, explicação](https://youtu.be/wLRPo8hydXc) · 2:05
  - 💻 **Prática (preveja a saída):** 3 blocos if/else no papel → rode → confira.

- [ ] **13.** 🎥 [TWP120 — Exercício de velocidade (resolução)](https://youtu.be/NvVVMPIJmdI) · 4:01
  - 💻 **Prática:** resolva o problema da velocidade sozinho antes do vídeo; depois compare.

- [ ] **14.** 🎥 [TWP125 — Estruturas aninhadas](https://youtu.be/qHGki5ZSfi0) · 2:39
  - 💻 **Prática:** `if` dentro de `if`: nota >= 7 E frequência >= 75% → "Aprovado".
  - 🌐 [BeeCrowd 1049 — Animal](https://www.beecrowd.com.br/judge/pt/problems/view/1049): cadeia de decisões clássica.

- [ ] **15.** 🎥 [TWP130 — elif](https://youtu.be/NYD16LUbVKg) · 2:34
  - 💻 **Prática:** menu com `elif`: 1=Sacar, 2=Depositar, 3=Sair.
  - 🌐 [BeeCrowd 1038 — Lanche](https://www.beecrowd.com.br/judge/pt/problems/view/1038): tabela de preços com `elif`.

- [ ] **16.** 🎥 [TWP135 — Dicas da Lista II](https://youtu.be/jVlwYb8AiCs) · 5:31
  - 📝 **ANTES de assistir 16 e 17:** resolva a **Lista II** (repo [PPZ], arquivo `Lista II.zip`).

- [ ] **17.** 🎥 [TWP140 — Lista II comentada](https://youtu.be/P7NzRyfc51M) · 7:36
  - 💻 Assista conferindo suas soluções da Lista II e corrija.

**🎯 Marco da semana 2:** Lista II resolvida + 3 exercícios BeeCrowd de decisão.

---

## 📆 Semana 3 — 🔁 Repetições (vídeos 18–24)

- [ ] **18.** 🎥 [TWP150 — Repetições: imprimindo de 1 a 3](https://youtu.be/QDTHpEPAhlo) · 5:06
  - 💻 **Prática:** `while` que imprime de 1 a 100.

- [ ] **19.** 🎥 [TWP160 — Imprimir de 1 até o número do usuário](https://youtu.be/NQ3RbmnwBTg) · 1:18
  - 💻 **Prática:** mesma ideia, mas o limite vem do `input()`.

- [ ] **20.** 🎥 [TWP165 — Pares, contadores e acumuladores](https://youtu.be/Vz6XNxReuNo) · 3:50
  - 💻 **Prática:** imprima só os pares de 0 a 50, contando quantos foram.
  - 🌐 [BeeCrowd 1059 — Números pares](https://www.beecrowd.com.br/judge/pt/problems/view/1059).

- [ ] **21.** 🎥 [TWP170 — Fatorial](https://youtu.be/Ur5u8BdMMr0) · 2:31
  - 💻 **Prática:** fatorial de um número do usuário, com `while`.

- [ ] **22.** 🎥 [TWP175 — Break (interrompendo o laço)](https://youtu.be/Sf0AVIInI30) · 3:45
  - 💻 **Prática:** laço infinito que para quando o usuário digita 0 (use `break`).

- [ ] **23.** 🎥 [TWP180 — While dentro de while + Lista III](https://youtu.be/e7Hq7EyURY4) · 9:26
  - 📝 **ANTES de assistir 23 e 24:** resolva a **Lista III** (repo [PPZ]).

- [ ] **24.** 🎥 [TWP185 — Resolução da Lista III](https://youtu.be/_gj5rOLTITo) · 5:24
  - 💻 Assista conferindo e corrigindo.
  - 🌐 Extra: [BeeCrowd 1071 — Soma de ímpares consecutivos](https://www.beecrowd.com.br/judge/pt/problems/view/1071).

**🎯 Marco da semana 3:** Lista III resolvida + fatorial + tabuada funcionando.

---

## 📆 Semana 4 — 📦 Listas e Strings (vídeos 25–31)

- [ ] **25.** 🎥 [TWP200 — Listas](https://youtu.be/MnlYp04aDu8) · 3:53
  - 💻 **Prática:** lista das 5 suas frutas favoritas → imprima a primeira, a última e o tamanho.

- [ ] **26.** 🎥 [TWP205 — Listas são trens de dados](https://youtu.be/ODmif6LX3pA) · 2:46
  - 💻 **Prática:** modifique um item da lista, adicione com `.append()`, remova com `.remove()`.

- [ ] **27.** 🎥 [TWP210 — Exercícios de listas](https://youtu.be/mOpSIrlSpFs) · 3:46
  - 💻 **Prática (faça antes!):** média de 5 notas armazenadas em uma lista + a maior nota (`.max()` ou laço).
  - 📁 Salve em `exercicios/notas.py`.

- [ ] **28.** 🎥 [TWP220 — Strings](https://youtu.be/HR8TfU6ZKkQ) · 3:28
  - 💻 **Prática:** peça o nome completo → imprima primeira letra, tamanho (`len`), 3 primeiras letras.

- [ ] **29.** 🎥 [TWP225 — Strings são imutáveis](https://youtu.be/YeIxGB-x4Ac) · 3:14
  - 💻 **Prática:** tente fazer `nome[0] = "X"` → observe e **documente o erro** na anotação do dia.

- [ ] **30.** 🎥 [TWP230 — Superpoderes das strings: métodos do objeto](https://youtu.be/BEmEvv1Tomg) · 6:28
  - 💻 **Prática:** com seu nome completo: `.upper()`, `.lower()`, `.strip()`, `.split()`, `.replace()`, contagem com `.count()`.

- [ ] **31.** 🎥 [TWP240 — Mês por extenso (exercício)](https://youtu.be/YQEyKsG7WZk) · 4:53
  - 💻 **Prática:** resolva sozinho antes/depois do vídeo: número do mês → nome por extenso.
  - 💻 **Desafio extra:** detector de **palíndromo** (compare a string com seu inverso `texto[::-1]`).

**🎯 Marco da semana 4:** média de notas + palíndromo funcionando.

---

## 📆 Semana 5 — 🎲 For, Funções, Random e Listas IV/V (vídeos 32–38)

- [ ] **32.** 🎥 [TWP250 — For: o while turbinado](https://youtu.be/bBeVUCX3MCM) · 4:35
  - 💻 **Prática:** refaça os pares de 0 a 50 usando `for i in range(...)`.
  - 🌐 [BeeCrowd 1067 — Números ímpares](https://www.beecrowd.com.br/judge/pt/problems/view/1067).

- [ ] **33.** 🎥 [TWP255 — Funções com def](https://youtu.be/Hkjx_723dG8) · 3:58
  - 💻 **Prática:** `def media(notas):` que recebe uma lista e retorna a média (reaproveite a semana 4!).

- [ ] **34.** 🎥 [TWP260 — Variáveis locais e globais](https://youtu.be/HZ6nI20Y92M) · 2:18
  - 💻 **Prática:** experimente acessar uma variável de fora da função → entenda o `NameError`.

- [ ] **35.** 🎥 [TWP265 — Random e funções aleatórias](https://youtu.be/ssLPCllT3l0) · 3:03
  - 💻 **Prática:** **jogo de adivinhação completo**: número aleatório 1–100, dicas "maior/menor", contagem de tentativas.

- [ ] **36.** 🎥 [TWP270 — Dicas das Listas IV e V](https://youtu.be/0bxgmJp5gQk) · 8:06
  - 📝 **ANTES de assistir 36–38:** resolva as **Listas IV e V** (repo [PPZ]).

- [ ] **37.** 🎥 [TWP275 — Resolução da Lista III Desafio](https://youtu.be/g-Ag4Yvjhww) · 5:09
  - 💻 Confira suas soluções dos desafios.

- [ ] **38.** 🎥 [TWP280 — Resolução das Listas IV e V](https://youtu.be/hRvlqsl24bk) · 8:42
  - 💻 Assista conferindo e corrija.

**🎯 Marco da semana 5:** jogo de adivinhação pronto + Listas IV/V resolvidas + primeira função própria.

---

## 📆 Semana 6 — 📂 Arquivos, Dicionários e POO (vídeos 39–41)

- [ ] **39.** 🎥 [TWP310 — Exercício "42 é a resposta para tudo"](https://youtu.be/0KU2ntx0MZc) · 4:36
  - 💻 **Prática:** acompanhe o exercício e rode o código do vídeo.

- [ ] **40.** 🎥 [TWP300 — Arquivos e Dicionários](https://youtu.be/EEnmjT4GVJM) · 12:53
  - 💻 **Prática (importante para DS!):** crie um arquivo `texto.txt` com algumas frases → programa que lê o arquivo e conta quantas vezes cada palavra aparece (dicionário).
  - 📁 Salve em `exercicios/contador-palavras.py` — este conceito volta na análise de dados.

- [ ] **41.** 🎥 [TWP305 — Classes e Objetos](https://youtu.be/52ns4X7Ny6k) · 9:09
  - 💻 **Prática:** crie a classe `ContaBancaria` com `saldo`, métodos `depositar()` e `sacar()`.

**🎯 Marco da semana 6:** contador de palavras + sua primeira classe funcionando.

---

## 📆 Semana 7 — 🏁 Revisões + Avaliação (vídeos 42–48)

- [ ] **42.** 🎥 [TWP350 — Revisão Geral 1](https://youtu.be/-dXU5549iDU) · 9:35
  - 💻 Faça os exercícios do vídeo junto.
- [ ] **43.** 🎥 [TWP360 — Revisão de Strings](https://youtu.be/3q1XLzDkvWc) · 12:41
- [ ] **44.** 🎥 [TWP365 — Revisão de Funções](https://youtu.be/GJEl8GOc0EM) · 6:39
- [ ] **45.** 🎥 [TWP370 — Revisão de Arquivos e Listas](https://youtu.be/QdOWWmj_AzQ) · 6:25
- [ ] **46.** 🎥 [TWP375 — Revisão de Dicionários](https://youtu.be/tqynXZ6AbK8) · 2:03
- [ ] **47.** 🎥 [TWP380 — Banco de Dados (conceito inicial)](https://youtu.be/wZa6Ufd-U3E) · 2:45
  - 💻 Anote: como isso se conecta com o Módulo 02 (SQL)?
- [ ] **48.** 🎥 [TWP400 — Exercícios e Desafios de Programação](https://youtu.be/YgyjwJy2-4A) · 8:18
  - 💻 Resolva os desafios apresentados.

**🎯 Marco final:** **quiz de revisão com o assistente** + avaliação prática → **Módulo 01 (Python) concluído** ✅

---

## ⏭️ De 49 em diante — OPCIONAL (não faz parte do trilho)

Vídeos 49–64 (Coding Bat, Google Python Class, revisão MIT, jogo da forca, palestras) = reforço extra, quando quiser. Não bloqueiam o Módulo 02 (SQL).

---

## 🔄 Seu ritual a cada par (vídeo + prática)

```
1. Assistir o vídeo → 2. Fazer a prática 💻 do par (nunca pular!)
→ 3. Salvar em exercicios/ → 4. Marcar [x] no par completo
→ 5. Avisar o assistente (registro no diário + commit)
```
