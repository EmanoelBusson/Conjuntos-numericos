"""Exemplo de segmentação de clientes com conjuntos (IDs fictícios)."""

def analisar_coortes(anterior, atual):
    """IDs únicos por período; taxa de retenção ausente quando base anterior vazia."""
    anterior, atual = set(anterior), set(atual)
    retidos = anterior & atual
    return {
        "anterior": len(anterior),
        "atual": len(atual),
        "retidos": len(retidos),
        "novos": len(atual - anterior),
        "perdidos": len(anterior - atual),
        "taxa_retencao": len(retidos) / len(anterior) if anterior else None,
    }

if __name__ == "__main__":
    import json
    print(json.dumps(analisar_coortes([1, 2, 3, 3], [2, 3, 4]), indent=2))
