import secrets
import string
import random

def gerar_senha(tamanho=12):
    caracteres = string.ascii_letters + string.digits
    
    senha = ''.join(secrets.choice(caracteres) for _ in range(tamanho))
    
    senha_list = list(senha)
    random.shuffle(senha_list)
    
    return ''.join(senha_list)

if __name__ == "__main__":
    print("Gerador de Passwords simples")
    print("===========================")
    
    try:
        tamanho = int(input("Digite o tamanho da senha (Padrão 12): ") or 12)
        if tamanho < 8:
            tamanho = 12
            print("Tamanho mínimo ajustado para 12.")
            
        senha = gerar_senha(tamanho)
        print("\nSenha gerada:")
        print(senha)
    except ValueError:
        print("Erro: Digite apenas números.")
        
