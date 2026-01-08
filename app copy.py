import os

def main():
    restaurantes = []

    def exibir_nome_programa():
        print("""
                Sabor Express
              """)
        
    def exibir_subtitulos(texto):
        linha = '*' * len(texto)
        print(linha)
        print(texto)
        print(linha)
        print('\n')
        
    def exibir_opcoes():
        print('Escolha uma opção')
        print('(1)Cadastrar novo restaurante')
        print('(2)Listar restaurantes')
        print('(3)Ativar restaurante')
        print('(4)Sair')
        opcao_escolhida = (input('\nDigite a opção: '))
        if(opcao_escolhida == '1'):
            cadastrar_restaurante()
        elif(opcao_escolhida == '2'):
            listar_restaurantes()
        elif(opcao_escolhida == '3'):
            ativar_restaurante()
        elif(opcao_escolhida == '4'):
            sair_sistema()
        else:
            os.system('clear')
            print('Opção Inválida')
            exibir_opcoes()

    def limpar_tela():
        os.system('clear')

    def sair_sistema():
        limpar_tela()
        print('Sistema encerado')
        
    def voltar_menu_opcoes(mensagem):
        print(f'\n{mensagem}')
        input('\nDigite qualquer tecla para voltar ao menu de opções: ')
        os.system('clear')
        exibir_opcoes()
 
    def cadastrar_restaurante():
        os.system('clear')
        texto = 'Cadastrar Restaurante'
        exibir_subtitulos(texto)
        nome_restaurante = input('Nome do restaurante: ').title()
        categoria = input('Categoria: ').title()
        dados_restaurante = {'nome': nome_restaurante, 'categoria': categoria, 'ativo': False}
        restaurantes.append(dados_restaurante)
        mensagem = (f'O restaurante {nome_restaurante} foi cadastrado com sucesso!')
        voltar_menu_opcoes(mensagem)
    
    def listar_restaurantes():
        os.system('clear')
        texto = 'Listando Restaurantes'
        exibir_subtitulos(texto)
        print(f'{'Nome'.ljust(25)} | {'Categoria'.ljust(25)} | {'Status'}\n')
        for restaurante in restaurantes:
            print(f'{restaurante['nome'].ljust(25)} | {restaurante['categoria'].ljust(25)} | {'Ativo' if restaurante['ativo'] else 'Inativo'}')
        mensagem = ' '
        voltar_menu_opcoes(mensagem)  

    # def ativar_restaurante():
    #     nome_restaurante = input('Digite o nome do restaurante que você deseja ativar: ')
    #     for restaurante in restaurantes:
    #             if(nome_restaurante == restaurante['nome']):
    #                 if(restaurante['ativo']):
    #                     print(f'Restaurante {nome_restaurante} já está ativo')
    #                 else:
    #                     restaurante['ativo'] = True
    #                     print(f'O restaurante {nome_restaurante} foi ativado com sucesso!')
    #                 break
    #     else:
    #         print('Restaurante não encontrado')
    #     limpar_tela()    

    def ativar_restaurante(): 
        os.system('clear')
        texto = 'Ativar Restaurantes'
        exibir_subtitulos(texto)
        nome_restaurante = input('Digite o nome do restaurante que você deseja ativar: ')
        restaurante_encontrado = False
        for restaurante in restaurantes:
                if(nome_restaurante == restaurante['nome']):
                    restaurante_encontrado = True
                    if(restaurante['ativo']):
                        print(f'Restaurante {nome_restaurante} já está ativo')
                    else:
                        restaurante['ativo'] = True
                        print(f'O restaurante {nome_restaurante} foi ativado com sucesso!')
                    break
        if(restaurante_encontrado == False):
            print('Restaurante não encontrado') 
        mensagem = ' '
        voltar_menu_opcoes(mensagem)      

    exibir_nome_programa()
    exibir_opcoes()


if __name__ == '__main__':
    main()