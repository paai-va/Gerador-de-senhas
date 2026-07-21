import random 

caracteres = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%"
TAMANHO_MINIMO = 5
TAMANHO_MAXIMO = 20

while True:
    try:
        tamanho = int(input("Digite o tamanho da senha: "))
        if tamanho < TAMANHO_MINIMO or tamanho > TAMANHO_MAXIMO:
            print(f"Por favor, digite um número entre {TAMANHO_MINIMO} e {TAMANHO_MAXIMO}.")
            continue
        break
    except ValueError:
        print("Por favor, digite um número válido.")

senha = ""
for _ in range(tamanho):
    senha += random.choice(caracteres)

print("Senha gerada:", senha)