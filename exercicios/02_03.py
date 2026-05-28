# Faça o programa de uma sorveteria, onde o usuário pode escolher:
# a. Tipo de sorvete: casquinha (R$1,00), cascão (R$2,50), cestinha (R$4,00)
# b. Sabor do sorvete: morango, creme, chocolate
# c. Cobertura: Caramelo (R$1,50), morango (R$1,50), chocolate (R$1,50), sem 
# cobertura (R$0,00)

tipo = input("Entre com o tipo de sorvete: [Casquinha (R$1,00) / Cascão (R$2,50) / Cestinha (R$4,00)] ")
tipo = tipo.lower() # caixa baixa

sabor = input("Entre com o sabor: [Morango / Creme / Chocolante] ")
sabor = sabor.lower()

cobertura = input("Entre com a cobertura: [Caramelo (R$1,50) / Morango (R$1,50) / Chocolate (R$1,50) / Sem Cobertura (R$0,00)] ")
cobertura = cobertura.lower()

valor = 0
if tipo == "casquinha":
    valor += 1
elif tipo == "cascão":
    valor += 2.5
elif tipo == "cestinha":
    valor += 4

if cobertura in ["caramelo", "morango", "chocolate"]:
    valor += 1.5

#total = float(valor)

txt = f"Seu sorvete {tipo} de {sabor} com cobertura de {cobertura} custou R${valor: .2f}"
print(txt)