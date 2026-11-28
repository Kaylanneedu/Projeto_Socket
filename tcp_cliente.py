import socket
import sys
import time
from common import resolver, receber_linha

nome = sys.argv[1] if len(sys.argv) > 1 else "calc_tcp"
expressao = " ".join(sys.argv[2:]) if len(sys.argv) > 2 else "ADD 2 3"

try:
    endereco = resolver(nome)
except OSError as e:
    print(f"servidor de nomes indisponivel ({e})")
    sys.exit(1)
if endereco is None:
    print(f"Servico '{nome}' nao encontrado.")
    sys.exit(1)

HOST, PORT = endereco
try:
    inicio = time.perf_counter()
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(3)
        s.connect((HOST, PORT))
        s.sendall((expressao + "\n").encode())
        data = receber_linha(s)
    fim = time.perf_counter()
    print(f"Received {data!r}")
    print(f"Tempo total: {(fim - inicio) * 1000:.3f} ms")
except OSError as e:
    print(f"Erro ao falar com o servico: {e}")