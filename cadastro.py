def cadastro():
    print('Informe suas credenciais:')
    nome = str(input('nome: ')).capitalize()
    email = str(input('email: ')).capitalize()
    senha = str(input('senha: ')).capitalize()        

    usuario = {
        'nome' : nome,
        'email' : email,
        'senha' : senha
    }

    print('Voce se cadastrou...')
    
    return usuario

u1 = cadastro()