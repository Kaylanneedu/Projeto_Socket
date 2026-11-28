# servidor_nomes.py - servidor de nomes (diretório de serviços)
import socket
import threading

HOST = "127.0.0.1"
PORT = 5000

tabela = {}                 # nome do serviço -> (ip, porta)
lock = threading.Lock()     # protege a tabela de acessos simultâneos


def processar(linha):
    """Recebe uma linha do protocolo e devolve a resposta (ou None se vazia)."""
    partes = linha.split()
    if not partes:
        return None

    comando = partes[0].upper()

    if comando == "REGISTER":                      # REGISTER nome ip porta
        if len(partes) == 4 and partes[3].isdigit() and 0 < int(partes[3]) < 65536:
            nome, ip, porta = partes[1], partes[2], int(partes[3])
            with lock:
                tabela[nome] = (ip, porta)
            print(f"[NOMES] registrado: {nome} -> {ip}:{porta}")
            return "OK"
        return "ERROR registro invalido"

    if comando == "LOOKUP":                        # LOOKUP nome
        if len(partes) == 2:
            with lock:
                entrada = tabela.get(partes[1])
            if entrada:
                return f"OK {entrada[0]} {entrada[1]}"
            print(f"[NOMES] servico nao encontrado: {partes[1]}")
            return "NOT_FOUND"
        return "ERROR lookup invalido"

    return "ERROR comando invalido"


def atender(conn, addr):
    """Roda em uma thread própria para cada conexão."""
    print(f"[NOMES] conexao de {addr}")
    buffer = b""
    with conn:
        while True:
            data = conn.recv(1024)
            if not data:                           # cliente fechou a conexão
                break
            buffer += data
            while b"\n" in buffer:                 # TCP é fluxo de bytes: separa por \n
                linha, buffer = buffer.split(b"\n", 1)
                resposta = processar(linha.decode(errors="replace"))
                if resposta is not None:
                    conn.sendall((resposta + "\n").encode())


with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind((HOST, PORT))
    s.listen()
    print(f"[NOMES] escutando em {HOST}:{PORT}")
    while True:
        conn, addr = s.accept()
        threading.Thread(target=atender, args=(conn, addr), daemon=True).start()