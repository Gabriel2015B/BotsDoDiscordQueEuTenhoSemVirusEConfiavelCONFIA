import random

elementos_senhas = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890!@#$%&*()?/;:[]+-_=.,"
tamanho_senha = int(input("Digite o tamanho da senha"))
senha = ""
for i in range(tamanho_senha):
    senha += random.choice(elementos_senhas)
print(senha)