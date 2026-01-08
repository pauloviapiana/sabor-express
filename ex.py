print('Python na Escola de Programação Alura')

nome  = 'Paulo'
idade = 22
print(f'Meu nome é {nome} e tenho {idade} anos')

print("""
        A
        L
        U 
        R
        A
      """)





#Arredondar valor de PI
pi_arredondado = 3.14159
print(f'O valor arredondado de pi é {pi_arredondado:.2f}') 





# Imprimir se numero é par ou ímpar
numero = int(input('Digite um número: '))
if(numero % 2 == 0):
    print('O númeor é par')
else:
    print('O número é ímpar')





#Verificar se é menor, adolescente ou maior de idade
idade = int(input('Digite a a sua idade: '))

if(idade <= 12):
    print('Menor de idade')
elif(idade <= 18):
    print('Adolescente')
elif(idade > 18):
    print('Maior de idade')




#Verificar login e senha
login = input('login: ')
senha = input('Senha:')

if(login == 'paulo.viapiana' and senha == '123'):
    print('Acesso concluído')
else:
    print('Acesso negado')





#Identificar coordenadas
x = int(input('Digite o valor de x: '))
y = int(input('Digite o valor de y: '))

if(x > 0 and y > 0):
    print('Primeiro Quadrante')
elif(x < 0  and y > 0):
    print('Segundo Quadrante')
elif(x and y < 0):
    print('Terceiro Quadrante')
elif(x > 0 and y < 0):
    print('Quarto Quadrante')
else:
    print('O ponto está localizado no eixo ou origem')






numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

nomes = ['Paulo', 'Otávio', 'Fabricio', 'Amábile']

anos = [2003, 2025]

#Percorrer todos os números da lista
for numero in numeros:
    print(numero)





#Calcular todos os números ímpares
soma_impares = 0
for i in range(1, 11, 2):
    soma_impares += i
print(soma_impares)





#Imprimir numeros de 1 a 10 de forma decrescente:
for i in range(10, 0, -1):
    print(i)




#Tabuada
numero_tabuada = int(input('Digite um número para descobrir sua tabudada: '))
for i in range(1, 11):
    resultado = numero_tabuada * i
    print('{} x {} = {}'.format(numero_tabuada, i, resultado))





valores = []
total = 0
try:
    for valor in valores:
        total = total + valor
    media = total / len(valores)
    print(f'Média dos valores: {media}')
except ZeroDivisionError:
    print('A lista está vazia, não é possível calcular a média')
except Exception as e:
    print(f'Ocorreu um erro: {e}')




#Modificar dicionário
pessoa = {
    'nome': 'Paulo',
    'idade': 22,
    'cidade': 'Biguaçu'
}

if('nome' in pessoa):
    print('Existe nome no dicionário pessoa!')

def atualizar_dado():
    pessoa['idade'] = 23
    print(pessoa['idade'])
    pessoa['profissao': 'Estagiário']
    print(pessoa['profissao'])
    del pessoa['idade']

atualizar_dado()





#numeros quadrados
numeros_quadrados = {x: x**2 for x in range(1, 6)}
print(numeros_quadrados)





frase = 'Tres pratos de trigo para tres tigres tristes'
contagem_palavras = {}
palavras = frase.split()
for palavra in palavras:
    contagem_palavras[palavra] = contagem_palavras.get(palavra, 0) + 1
print(contagem_palavras)