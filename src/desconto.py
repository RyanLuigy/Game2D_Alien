from abc import ABC, abstractmethod

class Desconto(ABC):
    @abstractmethod
    def calcular_desconto(self, valor: float) -> float:
        pass

class IDesconto(ABC):
    @abstractmethod
    def calcular_desconto(self, valor: float) -> float:
        raise NotImplementedError

class ICupom(ABC):
    @abstractmethod
    def aplicar_cupom(self, codigo: str) -> float:
        raise NotImplementedError

class IVIP(ABC):
    @abstractmethod
    def validar_usuario_vip(self, usuario: str) -> bool:
        raise NotImplementedError
    

# Príncipio O aplicado: Open/Closed

class DescontoPix (Desconto):
    def calcular_desconto(self, valor) -> float:
        return valor * 0.05
    
class DescontoCartao (Desconto):
    def calcular_desconto(self, valor) -> float:
        return valor * 0.02
    
class DescontoBoleto (Desconto):
    def calcular_desconto(self, valor) -> float:
        return valor * 0
    
class DescontoTroca (Desconto):
    def calcular_desconto(self, valor) -> float:
        return valor * 1
    
class DescontoPremium (Desconto):
    def calcular_desconto(self, valor) -> float:
        return valor * 0.3
    

# Príncipio I aplicado: Segregação de Interface

class DescontoNormal (IDesconto):
    def calcular_desconto(self, valor: float) -> float:
        return valor * 0.1

class DescontoVIP (IDesconto, ICupom, IVIP):
    def calcular_desconto(self, valor: float) -> float:
        return valor * 0.2

    def aplicar_cupom(self, codigo: str) -> float:
        if codigo == "VIP10":
            return 10.0
        return 0.0

    def validar_usuario_vip(self, usuario:str) -> bool:
        return usuario in ["usuario1", "usuario2", "usuario3"]
    
descontos = {
    "pix": DescontoPix,
    "cartao": DescontoCartao,
    "boleto": DescontoBoleto,
    "troca": DescontoTroca,
    "vip": DescontoVIP
}


# Príncipio D aplicado: Inversão de Dependência

class Pedido:
    def __init__(self, valor: float, metodo_pagamento: str, descontos=descontos):
        self.valor = valor
        self.metodo_pagamento = metodo_pagamento
        self.tipos_desconto = descontos

    def obter_tipo_desconto(self, metodo_pagamento: str) -> Desconto:
        classe_desconto = self.tipos_desconto.get(metodo_pagamento)
        if classe_desconto:
            return classe_desconto()
        else:
            print("Método de pagamento inválido.")
            return None

    def total(self, valor_desconto: float) -> float:
        return self.valor - valor_desconto
    
def main():
    valor = float(input("Digite o valor da compra: "))
    metodo_pagamento = input(f"Digite o método de pagamento ({', '.join(descontos.keys())}): ").lower()

    pedido = Pedido(valor, metodo_pagamento)
    desconto = pedido.obter_tipo_desconto(metodo_pagamento)

    valor_desconto = desconto.calcular_desconto(valor)
    valor_final = pedido.total(valor_desconto)

    print(f"Valor do desconto: R$ {valor_desconto:.2f}")
    print(f"Valor final a pagar: R$ {valor_final:.2f}")

if __name__ == "__main__":
    main()