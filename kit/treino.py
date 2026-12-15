#!/usr/bin/env python3
"""Treino cego de pronúncia: mostra a palavra, o aluno escolhe o som, o programa confere.

Uso:
  python3 kit/treino.py x          # treino da letra X
  python3 kit/treino.py l          # treino do L final
  python3 kit/treino.py x --n 8    # 8 palavras
  python3 kit/treino.py x --seed 1 # ordem fixa (para teste)

Só lê kit/palavras.json. Não usa internet nem API.
"""
import argparse
import json
import random
import sys
from pathlib import Path

ARQ = Path(__file__).with_name("palavras.json")


def carregar(situacao, caminho=ARQ):
    dados = json.loads(Path(caminho).read_text(encoding="utf-8"))
    if situacao not in dados:
        raise KeyError(f"situação desconhecida: {situacao}. Opções: {', '.join(dados)}")
    return dados[situacao]


def conferir(item, escolha, atalhos=None):
    """True se a escolha bate com a resposta do item.

    Aceita o número da opção ou o atalho do som (ex.: "ch", "cs", "z", "s" no X), sem diferença de maiúsculas.
    """
    e = str(escolha).strip().lower()
    e = (atalhos or {}).get(e, e)
    return e == item["resposta"]


def sortear(itens, n, seed=None):
    rng = random.Random(seed)
    n = min(n, len(itens))
    return rng.sample(itens, n)


def rodar(situacao, n=10, seed=None, entrada=input, saida=print):
    s = carregar(situacao)
    saida(f"\n{s['titulo']}  ({s['dica']})")
    for k, v in s["opcoes"].items():
        saida(f"  {k} = {v}")
    if s.get("atalhos"):
        saida("Responda com o número ou com o som (" + ", ".join(s["atalhos"]) + ").")
    certas, erros = 0, []
    for item in sortear(s["itens"], n, seed):
        r = entrada(f"\n{item['palavra'].upper()} -> qual som? ").strip()
        if conferir(item, r, s.get("atalhos")):
            certas += 1
            saida("  certo. " + item["nota"])
        else:
            erros.append(item["palavra"])
            saida(f"  não. É {s['opcoes'][item['resposta']]}. {item['nota']}")
    total = certas + len(erros)
    saida(f"\nAcertos: {certas} de {total}")
    if erros:
        saida("Revise: " + ", ".join(erros))
    return certas, erros


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("situacao")
    p.add_argument("--n", type=int, default=10)
    p.add_argument("--seed", type=int, default=None)
    a = p.parse_args(argv)
    try:
        rodar(a.situacao, a.n, a.seed)
    except KeyError as e:
        print(e, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
