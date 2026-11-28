PY ?= python3

.PHONY: names tcp-server udp-server tcp-client udp-client missing-client bench

names:
	$(PY) servidor_nomes.py

tcp-server:
	$(PY) tcp.py

udp-server:
	$(PY) udp.py

tcp-client:
	$(PY) tcp_cliente.py calc_tcp MUL 4 5

udp-client:
	$(PY) udp_cliente.py calc_udp DIV 9 3

missing-client:
	-$(PY) tcp_cliente.py servico_fantasma

bench:
	$(PY) bench.py