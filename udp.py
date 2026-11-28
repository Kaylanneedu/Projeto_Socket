import socket
import sys
import threading
from calc import calcular
from common import registrar

HOST = "127.0.0.1"
PORT = 6001                 # diferente da porta do TCP
NOME = "calc_udp"


def responder(sock, data, addr):
    pedido = data.decode(errors="replace")
    resposta = calcular(pedido)
    print(f"{addr}: '{pedido.strip()}' -> '{resposta}'")
    sock.sendto((resposta + "\n").encode(), addr)


try:
    print("registro:", registrar(NOME, HOST, PORT))   # registro via TCP
except OSError as e:
    print(f"servidor de nomes indisponivel ({e})")
    sys.exit(1)

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
    s.bind((HOST, PORT))
    print(f"escutando em {HOST}:{PORT}")
    while True:
        data, addr = s.recvfrom(1024)
        threading.Thread(target=responder, args=(s, data, addr), daemon=True).start()