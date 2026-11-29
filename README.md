# Projeto CIN154 - Cliente-Servidor TCP/UDP

Sistema de comunicação com **servidor de nomes**, serviço de **calculadora via TCP**
e serviço de **calculadora via UDP**. Os serviços se registram no servidor de nomes
ao iniciar, e os clientes consultam o servidor de nomes antes de falar com o serviço.

## Requisitos
- Python 3.8 ou superior (somente biblioteca padrão)
- Opcional: `make` (sem ele, use os comandos `python` indicados)

## Arquivos
| Arquivo | Função |
|---|---|
| `servidor_nomes.py` | Servidor de nomes (TCP, thread por conexão) |
| `tcp.py` | Serviço de calculadora via TCP |
| `udp.py` | Serviço de calculadora via UDP |
| `tcp_cliente.py` | Cliente TCP (resolve o nome, chama o serviço, mede o tempo) |
| `udp_cliente.py` | Cliente UDP (idem, com timeout) |
| `calc.py` | Lógica da calculadora, compartilhada por TCP e UDP |
| `common.py` | Funções para falar com o servidor de nomes |
| `bench.py` | Mede o tempo médio de TCP e UDP (100 requisições) |

## Portas
| Componente | Endereço |
|---|---|
| Servidor de nomes (TCP) | 127.0.0.1:5000 |
| Calculadora TCP | 127.0.0.1:6000 |
| Calculadora UDP | 127.0.0.1:6001 |

## Como executar
Abra um terminal para cada processo, **nesta ordem**:

| # | Com make | Sem make |
|---|---|---|
| 1 | `make names` | `python servidor_nomes.py` |
| 2 | `make tcp-server` | `python tcp.py` |
| 3 | `make udp-server` | `python udp.py` |
| 4 | `make tcp-client` | `python tcp_cliente.py calc_tcp MUL 4 5` |
| 5 | `make udp-client` | `python udp_cliente.py calc_udp DIV 9 3` |
| 6 | `make missing-client` | `python tcp_cliente.py servico_fantasma` |
| 7 | `make bench` | `python bench.py` |

Se `python3` não existir no seu sistema, use `make PY=python <alvo>`.
Os serviços precisam subir **depois** do servidor de nomes.

## Protocolo (texto, mensagens terminadas em `\n`)
- Servidor de nomes: `REGISTER nome ip porta` -> `OK` ou `ERROR ...`;
  `LOOKUP nome` -> `OK ip porta` ou `NOT_FOUND`
- Calculadora: `ADD|SUB|MUL|DIV a b` -> `OK resultado` ou `ERROR ...`

## Integrantes
- Kaylanne Eduarda Santos da Silva