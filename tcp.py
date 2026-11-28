import socket
import sys
import threading
from calc import calcular
from common import registrar

HOST = "127.0.0.1"
PORT = 6000
NOME = "calc_tcp"


def atender(conn, addr):
    print(f"Connected by {addr}")
    buffer = b""
    with conn:
        while True:
            data = conn.recv(1024)
            if not data:
                break
            buffer += data
            while b"\n" in buffer:
                linha, buffer = buffer.split(b"\n", 1)
                resposta = calcular(linha.decode())
                conn.sendall((resposta + "\n").encode())


try:
    print("registro:", registrar(NOME, HOST, PORT))
except OSError as e:
    print(f"servidor de nomes indisponivel ({e})")
    sys.exit(1)

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind((HOST, PORT))
    s.listen()
    print(f"escutando em {HOST}:{PORT}")
    while True:
        conn, addr = s.accept()
        threading.Thread(target=atender, args=(conn, addr), daemon=True).start()