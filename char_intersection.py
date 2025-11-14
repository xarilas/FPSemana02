import re

f1 = re.findall(r"\w+|[^\w\s]", input())
f2 = re.findall(r"\w+|[^\w\s]", input())

comum = set(f2)

resultado = [token for token in f1 if token in comum]

palavras = [t for t in resultado if t.isalpha()]
sinais = [t for t in resultado if not t.isalpha()]

saida = sorted(palavras) + sorted(sinais)

print(" ".join(saida))