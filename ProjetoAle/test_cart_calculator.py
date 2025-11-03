import pytest
 
from cart_calculator import CartCalculator, CartItem, Voucher, VoucherType
 
def test_calcular_total_sem_voucher():
    calc = CartCalculator()
    item1 = CartItem(price=10.00, quantity=2)
    item2 = CartItem(price=5.00, quantity=1)
    items = [item1, item2]
    voucher = None
    valor_esperado = 25.00
    valor_calculado = calc.calculateTotal(items, voucher)
    assert valor_calculado == valor_esperado
 
def test_calcular_total_com_voucher_fixo():
    calc = CartCalculator()
    item1 = CartItem(price=10.00, quantity=2)
    item2 = CartItem(price=5.00, quantity=1)
    items = [item1, item2]
    voucher = Voucher(type=VoucherType.FIXED_AMOUNT, value=5.00)
    valor_esperado = 20.00
    valor_calculado = calc.calculateTotal(items, voucher)
    assert valor_calculado == valor_esperado
 
def test_calcular_total_com_voucher_percentual():
    calc = CartCalculator()
    item1 = CartItem(price=20.00, quantity=2)
    item2 = CartItem(price=10.00, quantity=1)
    items = [item1, item2]
    voucher = Voucher(type=VoucherType.PERCENTAGE, value=10.0)
    valor_esperado = 45.00
    valor_calculado = calc.calculateTotal(items, voucher)
    assert valor_calculado == valor_esperado
 
def test_total_nunca_deve_ser_negativo_com_voucher_fixo():
    calc = CartCalculator()
    item1 = CartItem(price=10.00, quantity=1)
    items = [item1]
    voucher = Voucher(type=VoucherType.FIXED_AMOUNT, value=15.00)
    valor_esperado = 0.00
    valor_calculado = calc.calculateTotal(items, voucher)
    assert valor_calculado == valor_esperado
 
def test_calcular_total_com_lista_vazia():
    calc = CartCalculator()
    # Lista de itens está vazia
    items = []
    voucher = None
    # O valor esperado para um carrinho vazio é 0.00
    valor_esperado = 0.00
 
    # --- Act (Agir) ---
    valor_calculado = calc.calculateTotal(items, voucher)
 
    # --- Assert (Verificar) ---
    assert valor_calculado == valor_esperado
 
def test_deve_lancar_excecao_com_lista_nula():
    calc = CartCalculator()
    # Lista de itens é Nula (None)
    items = None
    voucher = None
    # --- Act & Assert (Agir e Verificar) ---
    # Agora o 'with' vai capturar o ValueError e o teste vai passar
    with pytest.raises(ValueError):
        calc.calculateTotal(items, voucher)