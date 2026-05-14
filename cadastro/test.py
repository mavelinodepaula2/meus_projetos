from BD import usuario

usuarios = usuario.select()

if len(usuarios)==0:
    print("Nenhum usuário encontrado.")
for user in usuarios:
        print(f"Nome: {user.nome}, Email: {user.email}, Senha: {user.senha}")

""" python -m uvicorn main:main --reload """

""" 
usuario.delete().execute() """