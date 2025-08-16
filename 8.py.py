"""5. Faça um Programa que converta metros para centímetros."""
"""
metros = float(input('Metros: '))
centimetros = metros * 100
print(f'{metros} m = {centimetros} cm') 
"""
# exercicio em função

def converter_metros_centimentos():
    metros = float(input('Metros: '))
    centimetros = metros * 100
    print(f'{metros} m = {centimetros} cm') 


def calcular_area_circulo():
    raio = float(input('Informe o raio de um círculo: '))
    area = float((raio ** 2) * 3.14)  # (A = π r²) pi=3,1415
    print(f'Com um círculo de raio {raio} temos um círculo de área {area}.') 

def area_quadrado():
    lado = float(input('Informe o lado de um quadrado: '))        
    dobro = (lado**2) * 2                   
    area = lado**2  
    print(f'O dobro área do quadrado informado é de {dobro}')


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
menu()            


