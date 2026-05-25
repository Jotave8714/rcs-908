import sys
from collections import deque


def main():
    dados = sys.stdin.buffer.read().split()
    idx = 0
    total = len(dados)

    saida = []
    primeiro_caso = True

    while idx < total:
        if not primeiro_caso:
            saida.append("")
        primeiro_caso = False

        N = int(dados[idx]); idx += 1

        custo_original = 0
        adj_arvore = [[] for _ in range(N + 1)]
        arestas_atuais = []

        for i in range(N - 1):
            u = int(dados[idx]); v = int(dados[idx + 1]); w = int(dados[idx + 2])
            idx += 3
            custo_original += w
            arestas_atuais.append([u, v, w])
            adj_arvore[u].append([v, w, i])
            adj_arvore[v].append([u, w, i])

        K = int(dados[idx]); idx += 1
        novas_arestas = []
        for _ in range(K):
            u = int(dados[idx]); v = int(dados[idx + 1]); w = int(dados[idx + 2])
            idx += 3
            novas_arestas.append((u, v, w))

        M = int(dados[idx]); idx += 1
        idx += M * 3

        custo_novo = custo_original

        novas_arestas.sort(key=lambda a: a[2])

        for (nu, nv, nw) in novas_arestas:
            if nu == nv or N == 1:
                continue

            pai = [-1] * (N + 1)
            aresta_pai = [-1] * (N + 1)
            visitado = bytearray(N + 1)
            visitado[nu] = 1

            fila = deque([nu])
            while fila:
                no = fila.popleft()
                if no == nv:
                    break
                for vizinho, _, eidx in adj_arvore[no]:
                    if not visitado[vizinho]:
                        visitado[vizinho] = 1
                        pai[vizinho] = no
                        aresta_pai[vizinho] = eidx
                        fila.append(vizinho)

            peso_max = -1
            idx_max = -1
            atual = nv
            while atual != nu:
                eidx = aresta_pai[atual]
                pw = arestas_atuais[eidx][2]
                if pw > peso_max:
                    peso_max = pw
                    idx_max = eidx
                atual = pai[atual]

            if nw < peso_max:
                custo_novo -= peso_max - nw

                ou = arestas_atuais[idx_max][0]
                ov = arestas_atuais[idx_max][1]
                adj_arvore[ou] = [e for e in adj_arvore[ou] if e[2] != idx_max]
                adj_arvore[ov] = [e for e in adj_arvore[ov] if e[2] != idx_max]

                arestas_atuais[idx_max] = [nu, nv, nw]
                adj_arvore[nu].append([nv, nw, idx_max])
                adj_arvore[nv].append([nu, nw, idx_max])

        saida.append(str(custo_original))
        saida.append(str(custo_novo))

    sys.stdout.write("\n".join(saida) + "\n")


main()
