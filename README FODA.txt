Esse repositório foi feito para estudar lógica de programação na hora de mexer com cálculos, numeros, strings, variáveis e a porra toda em Python. Embora não seja feito pra levar a sério, ainda assim gostaria que não copiassem meus códigos e divulgassem como de vocês.
Caso desejem, podem simplesmente alterar o código a bel prazer e adicionar aqui, mas façam um changelog pra dizer o que vocês mudaram e onde vocês mudaram.
exemplo:
# Tabuada v1
while True:
    print('-' * 30)
    print('Tabuada de números quaisquer')

    try:
        num = float(input('Digite um número: '))
    except:
        print('❌ Digite só números!')
        continue
    print('-' * 30)
    print('-' * 30)
    print(f'Tabuada do {num}:')
    for i in range(1, 11):
        print('{} x {} = {:.2f}'.format(num, i, num * i))
    print('-' * 30)
    print('Você gostaria de calcular novamente? s/n')
    resposta = input().lower()
    if resposta == 's':
        print('Reiniciando o programa...')
    else:
        print('-' * 30)
        print('Encerrando o programa...')
        print('-' * 30)
        print('Encerrando o programa. Obrigado por utilizar!')
        input()
        break

# Aqui entra o changelog e o código:
Changelog calculadora v2:
Adicionada a marca dágua do criador na linha 'x'.
while True:
    print('-' * 30)
    print('Tabuada de números quaisquer')

    try:
        num = float(input('Digite um número: '))
    except:
        print('❌ Digite só números!')
        continue
    print('-' * 30)
    print('-' * 30)
    print(f'Tabuada do {num}:')
    for i in range(1, 11):
        print('{} x {} = {:.2f}'.format(num, i, num * i))
    print('-' * 30)
    print('Você gostaria de calcular novamente? s/n')
    resposta = input().lower()
    if resposta == 's':
        print('Reiniciando o programa...')
    else:
        print('-' * 30)
        print('Encerrando o programa...')
        print('-' * 30)
        print('Encerrando o programa. Obrigado por utilizar!')
        print('ᶠᵉⁱᵗᵒ ᵖᵒʳ ᵃˢᵗʳᵒᵖᵘˡˢᵉ')
        input()
        break
