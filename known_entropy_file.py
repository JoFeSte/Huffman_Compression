import numpy as np

#Como sou apenas eu, a matricula 2 e minha matricula invertida
MATRICULA_1 = 241039331
MATRICULA_2 = 133930142
NUM_BYTES = 5_000_000
OUTPUT_PATH = "corpus_experimental\\fonte_sintetica.bin"

m = (MATRICULA_1 + MATRICULA_2) % 100
k = 4 + (m % 5)
r = 0.55 + 0.02 * ((m // 5) % 10)

alfabeto = np.arange(k, dtype=np.uint8)
p = (r ** alfabeto) * (1 - r) / (1 - r ** k)

H_teorica = -np.sum(p * np.log2(p))

rng = np.random.default_rng(seed=42)
dados = rng.choice(alfabeto, size=NUM_BYTES, p=p)

with open(OUTPUT_PATH, "wb") as f:
    f.write(dados.tobytes())

contagens = np.bincount(dados, minlength=k)
p_empirico = contagens / NUM_BYTES
p_nonzero = p_empirico[p_empirico > 0]
H_empirica = -np.sum(p_nonzero * np.log2(p_nonzero))

print(f"Arquivo gerado: {OUTPUT_PATH} ({NUM_BYTES} bytes)")
print(f"m = {m}")
print(f"k = {k}")
print(f"r = {r:.2f}")
print(f"Entropia teórica H(X)  = {H_teorica:.6f} bits/símbolo")
print(f"Entropia empírica H^   = {H_empirica:.6f} bits/símbolo")
print(f"Intervalo esperado L   = [{H_teorica:.6f}, {H_teorica + 1:.6f})")