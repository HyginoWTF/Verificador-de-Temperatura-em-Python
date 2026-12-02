temperatura = float(input('Digite a temperatura atual: '))

if temperatura >= 35:
    print('A temperatura esta muito quente.')
elif temperatura >= 25:
    print('A temperatura esta quente.')
elif temperatura >= 16:
    print('A temperatura esta agradavel.')
elif temperatura < 16:
    print('O tempo esta frio.')