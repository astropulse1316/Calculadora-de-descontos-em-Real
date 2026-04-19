while True:
    try:
        # Coloca os dois inputs no mesmo try
        preco = float(input('Qual é o preço do produto? R$'))
        desconto_porcentagem = float(input('Qual a porcentagem do desconto? '))

        # Faz o cálculo aqui dentro, onde você tem certeza que os números são válidos
        preco_final = preco - (desconto_porcentagem / 100 * preco)

        print(f'O produto que antes custava R${preco:.2f}, recebeu um desconto de {desconto_porcentagem}% '
              f'e agora custa R${preco_final:.2f}')

    except ValueError:
        print('Digite apenas números, mané!')
        continue  # Volta para o topo do while e tenta de novo

    resposta = input('Deseja calcular novamente? (s/n): ').lower()
    if resposta != 's':
        print('Obrigado por utilizar o programa!')
        input('Aperte enter para encerrar.')
        break