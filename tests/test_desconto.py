import pytest

from src.desconto import DescontoNormal, DescontoPremium, DescontoVIP

def test_calcular_desconto_normal():
    desconto = DescontoNormal()
    valor_desconto = desconto.calcular_desconto(100)
    assert valor_desconto == 10, f"Esperado 10, mas obteve {valor_desconto}"

@pytest.fixture
def desconto_vip():
    return DescontoVIP()

def test_desconto_vip_100(desconto_vip):
    assert desconto_vip.calcular_desconto(100) == 20, "Desconto VIP para valor 100 deve ser 20"

def test_desconto_vip_200(desconto_vip):
    assert desconto_vip.calcular_desconto(200) == 40, "Desconto VIP para valor 200 deve ser 40"

@pytest.mark.parametrize("valor, esperado", [
    (100, 30), 
    (200, 60), 
    (300, 90),
])

def test_desconto_premium_parametrizado(valor, esperado):
    desconto = DescontoPremium()
    assert desconto.calcular_desconto(valor) == esperado, f"Desconto Premium para valor {valor} deve ser {esperado}"