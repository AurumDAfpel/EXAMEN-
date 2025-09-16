saldoini = 1000
isActive = True
variableGlobal = 0

home = "1. consultar saldo 2. depositar dinero 3. retirar dinero 4. salir"

print("bienvenido al cajero automatico")
print(home)
  
while isActive == True:
    
    opcion = int(input("ingresa una opcion (0-3): "))
    
    if opcion <0 or opcion >3:

        print("opcion invalida")
        
    elif opcion == 1:
        
        def saldoact(saldo):
            
            saldo = saldoini + variableGlobal
            
            return saldo 
            
        pass
        
    elif opcion == 2:
        
        dinero=float(input("ingresa el dinero a depositar: "))
        
        def deposito (dinero):
                
                if dinero > 0:
                    
                    nuevosaldo = variableGlobal + dinero
                    
                    variableGlobal = nuevosaldo
                    
                    return nuevosaldo
                    
                elif dinero <= 0:
                    
                    print("valor invalido")
            
        pass
    
    elif opcion == 3:
        
        dinero=float(input("ingresa el dinero a retirar: "))
        
        def retiro (dinero):
            
            if dinero <= 0:
                
                pass

            elif dinero > 0:
                
                nuevosaldo = variableGlobal - dinero
                
                variableGlobal = nuevosaldo
                
                return nuevosaldo
                
            elif dinero > saldo:
                
                print("no se cuentan con suficientes fondos")

    elif opcion == 0:
        
        print("gracias por usar el programa")
        
        isActive == False
        break
    