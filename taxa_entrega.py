def calcular_taxa_entrega(distancia_km: float) -> float:
    """
    Calcula a taxa de entrega com base na distância.
    Regras:
    - até 3 km (inclusive): taxa fixa de R$ 5,00
    - acima de 3 km: R$ 5,00 + R$ 1,50 por km excedente
    - distância negativa é inválida
    """
    if distancia_km < 0:
        raise ValueError("Distância inválida")

    if distancia_km <= 3:
        return 5.0

    km_excedente = distancia_km - 3
    return round(5.0 + (km_excedente * 1.5), 2)
