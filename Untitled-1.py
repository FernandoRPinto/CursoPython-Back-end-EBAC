usuario_correto ="Fernando"
senha_correta = "1234"

def verificar_login(usuario, senha):
    if usuario == usuario_correto and senha == senha_correta:
        return "Login bem-sucedido!"
    else:
        return "Login falhou!"

def main():
    while True:
        usuario = input("Digite o nome de usuário: ")

        if usuario.lower() == "sair":
         break
        
        senha = input("Digite a senha: ")

        mensagem = verificar_login(usuario, senha)

        print(mensagem)

if __name__ == "__main__":
    main()