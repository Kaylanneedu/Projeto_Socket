import socket

NOMES_ADDR = ("127.0.0.1", 5000)


def receber_linha(sock):
    """Lê do socket até chegar um \n e devolve a linha sem o \n."""
    dados = b""
    while not dados.endswith(b"\n"):
        parte = sock.recv(1024)
        if not parte:          # o outro lado fechou a conexão
            break
        dados += parte
    return dados.decode().strip()


def _perguntar_nomes(mensagem):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(3)
        s.connect(NOMES_ADDR)
        s.sendall((mensagem + "\n").encode())
        return receber_linha(s)


def registrar(nome, ip, porta):
    return _perguntar_nomes(f"REGISTER {nome} {ip} {porta}")


def resolver(nome):
    resposta = _perguntar_nomes(f"LOOKUP {nome}").split()
    if len(resposta) == 3 and resposta[0] == "OK":
        return resposta[1], int(resposta[2])
    return None