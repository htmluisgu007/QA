# Este é o arquivo cart_calculator.py
from enum import Enum, auto
 
# Requisito: Criar uma classe Voucher com um enum para o tipo
class VoucherType(Enum):
    PERCENTAGE = auto()
    FIXED_AMOUNT = auto()
 
class Voucher:
    def __init__(self, type: VoucherType, value: float):
        self.type = type
        self.value = value
 
# Requisito: Criar uma classe CartItem
class CartItem:
    def __init__(self, price: float, quantity: int):
        self.price = price
        self.quantity = quantity
 
# Requisito: Desenvolver um serviço CartCalculator
class CartCalculator:
    def calculateTotal(self, items, voucher):
        # 1. Validação de entrada
        # O PDF pede IllegalArgumentException, usei ValueError no Python
        if items is None:
            raise ValueError("Lista de itens não pode ser nula")
        # 2. Calcular o subtotal (soma de price * quantity)
        subtotal = 0.0
        for item in items: 
            subtotal += item.price * item.quantity
        # 3. Aplicar o voucher, se ele existir
        if voucher is not None:
            if voucher.type == VoucherType.FIXED_AMOUNT:
                subtotal -= voucher.value
            elif voucher.type == VoucherType.PERCENTAGE:
                desconto = subtotal * (voucher.value / 100)
                subtotal -= desconto
        # 4. O total final nunca pode ser menor que zero.
        if subtotal < 0:
            return 0.0
        # 5. Retorna o total final
        return subtotal