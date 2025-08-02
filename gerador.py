# bibliotecas
import interface
import funcionalidades

while True:
    # menu
    interface.cabecalho('Gerador de Senhas')
    qntd_senhas = funcionalidades.validacao_qntd('Quantas senhas serão geradas?  ')
    print('A SENHA deve ter:\n - Mínimo de 8 caracteres \n - Máximo de 128 caracteres')
    tam_senhas = funcionalidades.validacao_tsenha('Qual será o tamanho da(s) senha(s)? ')

    # gerador de senha
    senhas_geradas = funcionalidades.gerador_senhas(qntd_senhas, tam_senhas)

    # apresentação senhas
    interface.formatacao_senha(senhas_geradas)

    # sair ou continuar programa
    opc = interface.formatacao_opcoes(['Deseja continuar', 'Sair do programa'], 'Sua opção >> ')

    if opc == 2:
        interface.cabecalho('Saindo do programa...')
        break
