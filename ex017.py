d = float(input('indique uma distancia: '))
print(f'aa distancia é de {d} e vai custar R$: {(d*0.5)} reais' if d <= 200 else f'Essa viagem de {d} KM vai custar R$: {(d*0.45)} reais')