# Plano de educação: pronúncia do português do Brasil

Para quem: estrangeiros que aprendem português e brasileiros que ensinam. Formato: situações em que a mesma grafia tem sons diferentes. Cada situação vira uma ficha e um treino. Fonte de tudo: `pesquisa.md`.

## Ordem dos módulos
| # | Situação | Por que nesta ordem | Ficha | Estado |
|---|---|---|---|---|
| 1 | **A letra X** (caixa, táxi, exame, próximo) | O caso mais citado; quatro sons, bem documentado | `kit/fichas.md` ficha 1 | pronto |
| 2 | **S no fim da sílaba** (pasto, paz) | Variação regional forte (Rio e Recife × São Paulo) | ficha 2 | pronto |
| 3 | **T e D antes de "i"** (presidente, tia, dia) | Muda o som de duas letras em quase todo o Brasil | ficha 3 | pronto |
| 4 | **L no fim da sílaba** (Brasil, mal) | O "l" vira [w]; surpreende quem lê pela grafia | ficha 4 | pronto |
| 5 | **R** (início, entre vogais, fim) | Muita variação; falta IPA conferido em dicionário | — | a fazer, com dicionário |
| 6 | **E e O no fim** (leite, gato) e **é/ê, ó/ô** | A regra existe; faltam pares conferidos | — | a fazer |
| 7 | **Vogais nasais e ão, ães, õe** | Fonte boa para as categorias; faltam exemplos conferidos | — | a fazer |

Os módulos 5 a 7 só viram ficha quando as palavras forem conferidas em dicionário com transcrição (Houaiss, Aulete ou Priberam). A pesquisa não conseguiu consultar esses dicionários.

## Ritmo sugerido (1 situação por semana)
- Dia 1: ouvir a ficha (passo 1 do método) e agrupar.
- Dia 2: repetir em voz alta e gravar.
- Dia 3: treino cego no terminal (`python3 kit/treino.py x`).
- Dia 4: revisar só os erros.
- Dia 5: usar numa frase real e pedir a um falante para ouvir.

## Medida de progresso (para o aluno)
Acertos no treino cego de cada situação, em duas semanas seguidas. Meta sugerida, não medida: acertar 9 de 10 em duas sessões. Se errar o mesmo grupo duas vezes, voltar ao passo 2 do método.

## Limites
- É material de apoio: sem professor e sem escuta de falantes, a pronúncia não se fecha.
- O treino mostra a regra e a exceção, e diz quando há variação regional.
- Áudio de modelo (voz) ainda não existe neste kit. Quando entrar, será gerado com o inemavox local e conferido por um falante nativo.
