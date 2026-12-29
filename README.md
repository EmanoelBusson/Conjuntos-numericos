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
