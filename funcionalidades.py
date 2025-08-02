def validacao_qntd(msg):
    while True:
        try:
            resp = int(input(msg))
            if not resp > 0:
                print('O valor zero não é válido')
                continue
        except (ValueError, TypeError):
            print('Insira um valor válido')
            continue
        else:
            break
    return resp

def validacao_tsenha(msg):
    while True:
        try:
            resp = int(input(msg))
            if not 8 <= resp <= 128:
                print(f'O valor {resp} não atinge aos requisitos mínimos de caracteres.')
                continue
        except (ValueError, TypeError):
            print('Insira um valor válido')
            continue
        else:
            break
    return resp

def gerador_senhas(qntds, numsenha):
    from string import ascii_letters, digits, punctuation
    from numpy import random 
    cont = 0 
    lista_senhas = []
    while cont < qntds:
        numeros = digits
        letras = ascii_letters
        especiais = punctuation
        senha = list(letras+numeros+especiais)
        senhaf = ''.join(random.choice(senha, numsenha))
        if (  
            not any(caracteres in letras for caracteres in senhaf) or not any(caracteres in numeros for caracteres in senhaf) or not any(caracteres in especiais for caracteres in senhaf)
                                                                                                                            ):
            continue
        lista_senhas.append(senhaf)
        cont +=1

    return lista_senhas
