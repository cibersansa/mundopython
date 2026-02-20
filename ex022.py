#programa de aprovar emprestimo PERGUNTAR: VALOR DA CASA/SALARIO/ANOS PARA PAG
#CALCULAR A PRESTAÇÃO MENSAL SABENDO QUE ELA NÃO PODE PASSAR DE 30% DO SALARIO, SENÃO NEGAR
c = float(input('qual o valort do imóvel?: '))
s = float(input('qual é o valor do seu salario?: '))
a = int(input('em quantos anos pretende pagar?: '))
a = a*12
p = c/a
if p > (s*0.3):

    print('O seu emprestimo foi negado')
else:
    print(f'O seu emprestimo de {c} para pagar em {a} meses foi aprovado com uma parcela de {p:0.3} por mês')
