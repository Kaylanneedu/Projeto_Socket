import socket
import sys
import time
from common import resolver

nome = sys.argv[1] if len(sys.argv) > 1 else "calc_udp"
expressao = " ".join(sys.argv[2:]) if len(sys.argv) > 2 else "ADD 2 3"

try:
    endereco = resolver(nome)
except OSError as e:
    print(f"servidor de nomes indisponivel ({e})")
    sys.exit(1)
if endereco is None:
    print(f"Servico '{nome}' nao encontrado.")
    sys.exit(1)

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
    s.settimeout(2)         
    try:
        inicio = time.perf_counter()
        s.sendto((expressao + "\n").encode(), endereco)
        data, _ = s.recvfrom(1024)
        fim = time.perf_counter()
        print(f"Received {data.decode().strip()!r}")
        print(f"Tempo total: {(fim - inicio) * 1000:.3f} ms")
    except socket.timeout:
        print("Sem resposta do servico UDP (timeout de 2s).")