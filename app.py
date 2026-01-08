import os

restaurantes = [{'nome': 'Skina Dog',
                 'categoria': 'Lanchonete',
                 'ativo': True}, 

                {'nome': 'Saladas',
                  'categoria': 'Almoço',
                  'ativo': True},

                {'nome': 'Celesc',
                 'categoria': 'Restaurante',
                 'ativo': False}
                ]

def exibir_nome_do_programa():
    '''
    Docstring para exibir_nome_do_programa
    '''
    print("""
          
        𝕊𝕒𝕓𝕠𝕣 𝔼𝕩𝕡𝕣𝕖𝕤𝕤
      
          """)

def exibir_opcoes():
    '''
    Docstring para exibir as opcoes
    '''
    print('1. Cadastrar restaurante')
    print('2. Listar restaurante')
    print('3. Alterar estado do restaurante')
    print('4. Sair\n')

def finalizar_app():
    '''
    Docstring para finalizar o app
    '''
    exibir_subtitulos('Programa Finalizado')

def voltar_ao_menu_principal():
    '''
    Docstring para voltar oo menu_principal
    '''
    input('\nDigite uma tecla para voltar ao menu: ')
    main()


def opcao_invalida():
    '''
    Docstring para opcao invalida e digitar uma tecla para voltar ao menu
    '''
    print('Opção inválida!\n')
    input('Digite uma tecla para voltar ao menu')
    voltar_ao_menu_principal()

def exibir_subtitulos(texto):
    '''
    Exibir subtítulos conforme a opçao escolhida
    '''
    os.system('clear')
    linha = '*' * len(texto)
    print(linha)
    print(texto)
    print(linha)
    print()

def cadastrar_novo_restaurante():
    '''
    Docstring para cadastrar_novo_restaurante

    Inputs:
    - Nome do restaurante
    - Categoria

    Output:
    - Adiciona um novo restaurante a lista de restaurantes
    '''
    exibir_subtitulos('Cadastro de novos restaurantes')
    nome_do_restaurante = input('Digite o nome do restaurante que deseja cadastrar: ')
    categoria = input(f'Digite o nome da categoria do restaurante {nome_do_restaurante}: ')
    dados_restaurante = {'nome': nome_do_restaurante, 'categoria': categoria, 'ativo': False}
    restaurantes.append(dados_restaurante)
    print(f'O restaurante {nome_do_restaurante} foi cadastrado com sucesso\n')
    voltar_ao_menu_principal()

def listar_restaurantes():
    '''
    Docstring para listar restaurantes cadastrados e seus respectivos dados
    '''
    exibir_subtitulos('Listando restaurantes')
    print(f'{'Nome do Restaurante'.ljust(22)} | {'Categoria'.ljust(20)} | Status')
    for restaurante in restaurantes:
        nome_restaurante = restaurante['nome']
        categoria = restaurante['categoria']
        ativo ='ativado' if restaurante['ativo'] else 'desativado'
        print(f'- {nome_restaurante.ljust(20)} | {categoria.ljust(20)} | {ativo}')
    voltar_ao_menu_principal()

def alterar_estado_restautante():
    '''
    Docstring para alterar o estado do restautante para ativo ou desativo
    '''
    exibir_subtitulos('Alterando estado do restaurante')
    nome_restaurante = input('Digite o nome do restaurante: ')
    restaurante_encontrado = False

    for restaurante in restaurantes:
        if nome_restaurante == restaurante['nome']:
            restaurante_encontrado = True
            restaurante['ativo'] = not restaurante['ativo']
            mensagem = f'O restaurante {nome_restaurante} foi ativado com sucesso' if restaurante['ativo'] else f'O restaurante foi desativado com sucesso'
            print(mensagem)
    if not restaurante_encontrado:
        print('O restaurante não foi encontrado')

    voltar_ao_menu_principal()



def escolher_opcao():
    '''
    Docstring para escolher a opcao do menu de opções
    '''
    try:
        opcao_escolhida = int(input('Escolha uma opção: '))
        print(f'Voce escolheu a opção: {opcao_escolhida}')
        if(opcao_escolhida == 1):
            print('Cadastrar restautante')
            cadastrar_novo_restaurante()
        elif(opcao_escolhida == 2):
            print('Listar restaurantes')
            listar_restaurantes()
        elif(opcao_escolhida == 3):
            print('Alterar estado do restaurante')
            alterar_estado_restautante()
        elif(opcao_escolhida == 4):
            finalizar_app()
        else:
            opcao_invalida()
    except:
        opcao_invalida()


def main():
    '''
    Docstring para nevegar até main
    '''
    os.system('clear')
    exibir_nome_do_programa()
    exibir_opcoes()
    escolher_opcao()

if __name__ == '__main__':
    main()