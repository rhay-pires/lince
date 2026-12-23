<img src="docs/capa.png" width="100%" alt="Lince Delivery">

**[Abrir o site](https://rhay-pires.github.io/lince/)**

## O que é

A solução do teste técnico de uma vaga de dev júnior, feita em dupla na faculdade com ajuda de IA. A função `fechar_pedido` recebe os itens, a distância e o cupom e devolve o total de um pedido de delivery. O site mostra o código, roda os testes e usa a mesma conta num cardápio.

## As regras

- Pedido mínimo de R$ 20,00
- Frete de R$ 5,00 até 3 km e de R$ 9,00 até 8 km
- Frete grátis a partir de R$ 100,00
- Cupom `LINCE10`: 10% de desconto, até R$ 15,00
- Cupom `FRETEGRATIS`: zera o frete

## O erro que a IA deixou passar

A primeira versão passava nos 10 casos do teste, mas aceitava distância negativa e quantidade quebrada, como 1,5 lanche. Corrigimos os dois e eles também viraram teste.

## Como rodar os testes

No site, abra a aba **Testes**. Em Python:

```bash
cd python
python -m unittest -v
```
