# Fichas de pronúncia (português do Brasil)

Regras de pronúncia são tendências, não leis. Cada ficha traz a fonte em `pesquisa.md` (seção indicada) e diz o que não foi achado. Símbolos entre barras são do alfabeto fonético internacional, só onde a fonte os trouxe.

---

## Ficha 1: a letra X
Fonte: `pesquisa.md`, seção 1.

**A situação:** o X tem quatro sons.

| Som | Exemplos | Tendência | Cuidado |
|---|---|---|---|
| /ʃ/ ("ch") | caixa, peixe, enxame, xarope, xadrez, abacaxi | depois de ditongo (caixa, peixe), depois de "en-" (enxame, enxergar), no início da palavra (xarope, xadrez) | "trouxe" tem x depois de ditongo e soa /s/ |
| /ks/ (como "cs") | táxi, sexo, fixo, axila, tóxico | **sem regra clara**: memorize a palavra | palavras técnicas ou estrangeiras tendem a ter este som |
| /z/ | exame, exemplo, executar, exército, existir | "ex-" seguido de vogal | a fonte de Portugal e as de divulgação divergem em "ex-" + consoante: sem fonte confiável para o Brasil |
| /s/ | próximo, máximo, auxílio, texto, trouxe | **sem regra clara**: memorize a palavra | "trouxe" se diz "trousse"; "truxe" está errado |

**Não achado:** pronúncia de "sintaxe" e "excelente" no Brasil; "ex-" antes de consoante (extra, expor); variação regional do X.

**Como treinar (método):** ouvir cada grupo, agrupar por som, repetir em voz alta e fazer o treino cego (`python3 kit/treino.py x`).

---

## Ficha 2: S no fim da sílaba
Fonte: `pesquisa.md`, seção 2.

**A situação:** o "s" antes de consoante ou no fim da palavra muda conforme o lugar.

| Onde | "pasto" | "paz" | "futurismo" |
|---|---|---|---|
| Rio de Janeiro, parte do Nordeste (ex.: Recife) | [ˈpaʃtu] ("paxto") | [paʃ] | [futuˈɾiʒmu] |
| São Paulo e a maioria dos outros dialetos | [ˈpastu] | [pas] | [futuˈɾizmu] |

- Antes de vogal, o "s" final soa /z/ na grande maioria dos dialetos: "os ovos" soa "oz ovos".
- No Nordeste, o chiado é mais provável antes de consoante do que no fim da palavra; no Ceará, só antes de /t/ e /d/.
- **Cuidado:** as duas pronúncias são corretas na região de cada uma. A pergunta é "onde você vai usar".
- **Não achado:** o mapa completo das regiões. Os artigos acadêmicos (UFRJ, UFPB) estão só em resumo de busca.

---

## Ficha 3: T e D antes de "i"
Fonte: `pesquisa.md`, seção 4.

**A situação:** em "ti" e "di", e no "e" átono final dito como /i/, a maioria das regiões do Brasil diz [tʃ] e [dʒ].

| Palavra | Como se diz em "tʃ / dʒ" | Origem do dado |
|---|---|---|
| presidente | [pɾeziˈdẽtʃi] | exemplo da fonte (Wikipédia, inglês) |
| tia, dia | "tchia", "djia" | **aplicação da regra**, não transcrição da fonte |
| leite, onde | "leitchi", "ondji" | aplicação da regra (o "e" final vira /i/) |

- Em Portugal o som é diferente: [pɾɨziˈðẽt(ɨ)] para presidente.
- A fonte diz que a palatalização provavelmente começou no Rio e ainda é associada a lá; em "diversos dialetos" (Rio, Bahia). **Não é universal:** quais regiões a evitam, sem fonte confiável encontrada.

---

## Ficha 4: L no fim da sílaba
Fonte: `pesquisa.md`, seção 7.

**A situação:** o "l" no fim da sílaba, na maior parte do Brasil, soa como [w].

| Palavra | Pronúncia pela regra |
|---|---|
| Brasil | "Brasiw" |
| mal | "maw" |
| mau (grafia diferente, mesmo som final) | /ˈmaw/ (transcrito pela fonte) |

- **Exceções:** o extremo Sul (velarização, mais próxima do "l" de "mala") e as regiões de fala caipira (som de /ɹ/).
- **Cuidado:** "Brasil" e "mal" não são transcritas pela fonte; o que a fonte garante é a regra.
