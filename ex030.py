p = float(input('qual o valor do protuto: '))
m = int(input("""escolha o método de pagamento
- digite 1: à vista em dinheiro/cheque (10% de desconto)
- digite 2: à vista no cartão (5% de desconto) 
- digite 3: em até 2X no cartão (preço normal)
- digite 4: 3X ou mais no cartão (20% de juros)
Digite o número: """))

if m == 1:
    print(f'O valor a pagar é R${(p*0.9):0.3}')
elif m ==2:
    print(f'O valor a pagar é R${(p*0.95):0.3}')
elif m ==3:
    print(f'O valor a pagar é R${p:0.3}')
    print(f'Em duas parcelas de R${(p/2):0.3}')
elif m ==4:
    par = int(input('em quantas parcelas vc pretende pagar?: '))
    p = (p*1.2)
    print(f'O valor a pagar é R${p:0.3}')
    print(f'Em {par} parcelas de R${(p/par):0.3}')
else:
    print('comando inválido, digite um numero como indicado acima')