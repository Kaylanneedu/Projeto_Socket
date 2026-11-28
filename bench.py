# bench.py - mede o tempo médio de TCP e UDP (N requisições cada)
import socket
import statistics
import time
from common import resolver, receber_linha

N = 100
EXPR = b"ADD 2 3\n"

# TCP
ip, porta = resolver("calc_tcp")
tcp = []
for _ in range(N):
    t0 = time.perf_counter()
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((ip, porta))
        s.sendall(EXPR)
        receber_linha(s)
    tcp.append((time.perf_counter() - t0) * 1000)

# UDP
ip, porta = resolver("calc_udp")
udp = []
for _ in range(N):
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
        s.settimeout(2)
        t0 = time.perf_counter()
        s.sendto(EXPR, (ip, porta))
        s.recvfrom(1024)
        udp.append((time.perf_counter() - t0) * 1000)

for nome, v in (("TCP", tcp), ("UDP", udp)):
    print(f"{nome}: media={statistics.mean(v):.3f} ms  min={min(v):.3f}  "
          f"max={max(v):.3f}  desvio={statistics.stdev(v):.3f}")