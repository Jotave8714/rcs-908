# UVA 908 — Re-connecting Computer Sites

**Link:** https://onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=849

## Integrantes

- João Victor

## Linguagem

Python 3

## Como executar

```bash
python3 src/main.py < dados/entradas_do_problema.txt
```

Ou com entrada manual:

```bash
python3 src/main.py
```

## Modelagem como grafo ponderado

- **Vértices:** N sites de computadores
- **Arestas:** linhas de alta velocidade com custo mensal
- **Objetivo:** árvore geradora mínima (MST) — conectar todos os N sites com custo total mínimo

O problema fornece diretamente a MST T do grafo original com M arestas (N−1 arestas já selecionadas). O custo original é a soma dessas arestas. A tarefa é calcular a nova MST quando K novas arestas (K ≤ 10) são adicionadas.

## Algoritmo utilizado

**Kruskal incremental com substituição de aresta de ciclo.**

Dado que T já é a MST ótima para M arestas:

1. Custo original = soma das N−1 arestas de T (dado diretamente).
2. Para o custo novo: para cada nova aresta `(u, v, w)` (em ordem crescente de peso):
   - Encontra o caminho `u → v` na árvore T atual via BFS.
   - Identifica a aresta de maior peso `f` nesse caminho.
   - Se `w < peso(f)`: substitui `f` por `(u,v,w)` → T melhora, custo diminui.
3. As M arestas originais não precisam ser reprocessadas — T já representa a MST ótima delas.

### Por que a ordem crescente de peso é correta?

Processar as K novas arestas em ordem crescente de custo replica exatamente o passo de seleção do Kruskal: a aresta mais barata primeiro. Isso garante que a solução final seja globalmente ótima, mesmo quando múltiplas novas arestas interagem.

## Papel do Union-Find/DSU

Não foi necessário Union-Find explícito nessa variação. Como T é uma árvore, a detecção de ciclo é trivial: qualquer nova aresta `(u, v)` cria exatamente um ciclo — o caminho `u → v` em T mais a nova aresta. O BFS percorre esse caminho e identifica a aresta mais pesada para possível substituição.

## Variação de MST usada

**MST com arestas pré-fixadas + substituição incremental.** Não é Kruskal do zero: aproveitamos que T já é ótima para M arestas e apenas verificamos se as K novas arestas podem substituir alguma aresta de T para reduzir o custo.

## Análise de complexidade

| Etapa | Complexidade |
|---|---|
| Leitura de T e construção da árvore | O(N) |
| Pular M arestas originais | O(M) |
| Por nova aresta: BFS para achar caminho | O(N) |
| Total para K novas arestas | O(K · N) = O(10 · N) |
| **Total geral** | **O(N + M + K·N)** |

Memória dominante: lista de adjacência da árvore → O(N).

## Casos especiais relevantes

- **N = 1:** custo 0, nenhuma aresta necessária. Qualquer nova aresta é ignorada.
- **Nova aresta = aresta já em T:** custo do caminho no ciclo é a própria aresta; se o peso for igual, nenhuma melhora.
- **Múltiplas novas arestas com mesmo custo:** a ordenação crescente ainda funciona; a troca só ocorre se `w < max_path_weight` (estrito).
- **K novas arestas que interagem:** processar em ordem crescente garante resultado global ótimo.
- **Nova aresta com endpoints iguais (self-loop):** ignorada explicitamente.

## Evidência de Accepted

![Accepted](evidencias/image.png)
