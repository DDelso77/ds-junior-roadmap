
print('Operadores relacionais:')
A = 10
B = 15
print(A>B) # >>False
print(A<B) # >>True
print(A == B) # >>False
print(A == 42) # >>False
print(B != 42) # >> True

print('Operadores Lógicos:')
print(A == 10 or B == 42) # >>True => Isso porque o A é igual a 10.
print(A == 42 or B == 42) # >>False => Porque nenhua das opçoes é igual a 42.

notas = 7
faltas = 21
print(notas >= 6 and faltas <= 20) # >>#True porque notas é maior que 6 e False porque faltas é maior que 20.


print('Prática (preveja a saída!): escreva 6 comparações no interpretador (`3 > 2`, `10 == 10`, `5 != 5 and True`...\n— antes de rodar, chute o resultado no papel**. Depois confira.')

a = 3
b = 2

print(a > b) # Resposta: True;
print(10 == 10) # Resposta: True;
print(5 != 5) # Resposta: False;
print(5 != 5 and 5 == 5) # Resposta: False;
print(a > 2 and b > a) # Resposta: False;
print(a < 5 and b > 1) # Resposta: True;

