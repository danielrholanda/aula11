from funcao5 import converter_metros_centimentos
from funcao6 import calcular_area_circulo
from funcao7 import area_quadrado

def menu():
    while True:
        print('\n -- Menu de opções')
        print('1 - converter metros para centimetros')
        print('2 - Calcular área do Círculo')
        print('3 - calcular a área de um quadrado')
        print('0 - Sair')
        opcao = input('Escolha uma opção: ')
        if opcao == '1':
            converter_metros_centimentos()
        elif opcao == "2":
            calcular_area_circulo()
        elif opcao == "3":
            area_quadrado()
        elif opcao == '0' :
            print('Saindo do programa')
            break    
        else:
            print('Opção invalida')

#iniciar menu
if __name__=="__main__" : #importante para garantir que o menu só execute se for o arquivo principal
    menu()