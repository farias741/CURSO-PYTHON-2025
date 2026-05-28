# Faça um programa que verifique se a pessoa pertence à família “calvo” ou “silva”.

nome = input("Digite seu nome completo: ")
nome_split = nome.lower().split(" ")

#if "calvo" in nome or "silva" in  nome: 
    #print("Você pertence à família Calvo ou Silva")

#else:
    #print("Não pertece à família Calvo nem Silva")

if "calvo" in nome_split: # split faz isso  -> ["teo", "calvo"]
    print("Essa pessoa é Calvo")

if "silva" in nome_split: # ["silvana", "calvo"]
    print("Essa pessoa é Silva")

if "silva" not in nome_split and "calvo" not in nome_split:
    print("Essa pessoa não é Silva, nem Calvo")
