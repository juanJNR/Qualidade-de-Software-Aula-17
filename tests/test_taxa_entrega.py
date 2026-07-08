import pytest
from taxa_entrega import calcular_taxa_entrega


def test_taxa_fixa_ate_3km():
    assert calcular_taxa_entrega(2) == 5.0


def test_taxa_fixa_no_limite_de_3km():
    assert calcular_taxa_entrega(3) == 5.0


def test_taxa_proporcional_acima_de_3km():
    assert calcular_taxa_entrega(5) == 8.0


def test_distancia_negativa_gera_erro():
    with pytest.raises(ValueError):
        calcular_taxa_entrega(-1)
