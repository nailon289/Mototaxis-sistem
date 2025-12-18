joao = 0
carlos = 0
pedro = 0

while True:
    print("1- registrar corrida")
    print("2- ver corridas")
    print("3- sair")
    
    opcao = input("Escolha uma opcao:")
    
    if opcao == "1":
        print("Registrar corrida")

        nome = input("Digite o nome do mototaxista:").lower()
        
        if nome == "joao":
            joao+=1
            
        elif nome == "carlos":
            carlos+=1
                
        elif nome == "pedro":
            pedro+=1
                    
    elif opcao == "2":
        print("ver corridas")
        print(f"Corridas:joao = {joao} , carlos = {carlos}, pedro = {pedro}")
        
    elif opcao == "3":
        print("Saindo...")
        break
    else:
        print("opcao invalida")