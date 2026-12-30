# Conjuntos numéricos em Python

Exercício de estudo que demonstra operações entre conjuntos e visualização de interseções com diagrama de Venn. Utiliza dados didáticos, sem inferência estatística.

## Executar

```bash
python -m pip install -r requirements.txt
python Project/conjuntos_numericos.py
```

O script apresenta união, interseção, diferenças e diferença simétrica. O gráfico utiliza Matplotlib.

## Testar

```bash
python -m unittest discover -s tests -v
```

Os testes conferem os resultados esperados do exemplo sem abrir uma janela gráfica.

## Aplicação em análise de dados: retenção por período

O módulo `cohort_analysis.py` compara IDs distintos de clientes ativos em dois períodos fictícios. Calcula retidos (interseção), novos (diferença), perdidos (diferença inversa) e retenção (retidos / base anterior). Se a base anterior está vazia, a taxa é indefinida, não zero.

```bash
python cohort_analysis.py
python -m unittest discover -s tests -p 'test_cohort_analysis.py' -v
```

Exemplo: anterior [1, 2, 3, 3], atual [2, 3, 4]. Resultado: 2 retidos, 1 novo, 1 perdido, retenção de 66,7%. IDs são simulados; a função não distingue reativações de aquisições novas sem histórico adicional.
