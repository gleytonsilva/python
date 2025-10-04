'''52 - If, Else'''


velocidade = 20

if velocidade > 110:
    print(f'Acima da Velocidade Permitida: {velocidade}')
    print(f'Favor Reduzir a sua velocidade')
elif velocidade < 60:
    print(f'Favor dirigir acima de 80km/h')
else:
    print(f'Velocidade OK')