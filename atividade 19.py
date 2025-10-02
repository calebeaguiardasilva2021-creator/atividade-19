# Faça um dicionário com 3 frutas e seus respectivos preços. Depois, peça ao usuário para digitar o nome de uma fruta e exiba o preço correspondente.
frutas = {'banana':12.0,'maçã':13.5,'uva':6.0}
nomefr = input("Digite o nome da fruta que você deseja: ")

if nomefr =="banana":
    print(frutas['banana'])
if nomefr =="maçã":
    print(frutas['maçã'])
if nomefr =="uva":
    print(frutas['uva'])