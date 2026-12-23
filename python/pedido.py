from decimal import Decimal, ROUND_HALF_UP


def _formatar(valor):
    # Arredonda para 2 casas (centavos)
    valor = valor.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    # Troca ponto por vírgula e coloca "R$ " na frente
    return "R$ " + f"{valor:.2f}".replace(".", ",")


def fechar_pedido(itens, distancia_km, cupom):
    # REGRA 2: item inválido (qtd <= 0 ou preço < 0; preço zero pode)
    for preco, qtd in itens:
        if qtd <= 0 or preco < 0 or qtd != int(qtd):
            return "ERRO: item inválido"

    # REGRA 1: subtotal = soma de preço x quantidade
    # (Decimal evita erros de arredondamento do float)
    subtotal = sum(Decimal(str(p)) * Decimal(str(q)) for p, q in itens)

    # REGRA 3: pedido mínimo (vem antes da área de entrega, regra 9)
    if subtotal < Decimal("20"):
        return "ERRO: pedido mínimo de R$ 20,00"

    # Distância negativa não existe
    if distancia_km < 0:
        return "ERRO: distância inválida"

    # REGRA 4: frete por distância
    if distancia_km > 8:
        return "ERRO: fora da área de entrega"
    frete = Decimal("5") if distancia_km <= 3 else Decimal("9")

    # REGRA 5: frete grátis com subtotal >= 100 (antes do desconto, regra 8)
    if subtotal >= Decimal("100"):
        frete = Decimal("0")

    # REGRAS 6 e 7: cupom sem espaços e sem diferenciar maiúscula/minúscula
    desconto = Decimal("0")
    codigo = (cupom or "").strip().upper()
    if codigo == "LINCE10":
        # 10% do subtotal, no máximo R$ 15 (min escolhe o menor)
        desconto = min(subtotal * Decimal("0.10"), Decimal("15"))
    elif codigo == "FRETEGRATIS":
        frete = Decimal("0")
    # qualquer outro texto é ignorado, sem erro

    # REGRA 10: total = subtotal - desconto + frete
    return _formatar(subtotal - desconto + frete)


if __name__ == "__main__":
    # Exemplo rápido: 2 itens, 5 km, cupom LINCE10
    print(fechar_pedido([(30, 2), (10, 1)], 5, " lince10 "))
