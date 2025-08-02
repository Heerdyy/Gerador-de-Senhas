def linha(tam=40):
    return '~' * tam

def cabecalho(palavra):
    print(linha())
    print(palavra.center(40))
    print(linha())

def formatacao_senha(lista):
    from time import sleep
    print()
    cabecalho('Senhas geradas')
    for i, item in enumerate(lista):
        print(f'{i+1}ª senha: {item}')
        sleep(1)
    print(linha())

def formatacao_opcoes(lista, msg):
    for i, item in enumerate(lista):
        print(f'{i+1} - {item}')
    
    while True:
        try:
            opc = int(input(msg))
            if not 1 <= opc <= 2:
                print('Insira uma resposta válida')
                continue
        except (ValueError,TypeError):
            print('Insira uma resposta válida')
            continue
        else:
            break
    return opc