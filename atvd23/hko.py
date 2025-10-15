# Solicite ao usuário que escolha um método de pagamento: "pix", "cartão" ou "dinheiro".
#  Mostre uma mensagem diferente para cada opção,
#  como “Pagamento instantâneo via Pix” ou “Pagamento processado no cartão.”
print("Métodos de pagamento disponíveis:")
print("1. pix")
print("2. cartão") 
print("3. dinheiro")
mtd =input("digite sua forma de pagamento(pix/cartão/dinheiro): ").lower()
if mtd == "pix":
      print("Pagamento instantâneo via Pix.")
elif mtd == "cartão" or mtd == "cartao":
    print("Pagamento processado no cartão.")
elif mtd == "dinheiro":
    print("Pagamento em dinheiro. Aguarde o troco.")
else:
    print("Método de pagamento inválido.")