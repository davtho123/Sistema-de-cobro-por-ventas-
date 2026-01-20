#Inicio de programa
 
 
#Titulo del programa
 
print("\nFerreteria Carvajal Arana Perez")
print("=================================")
print("Sistema de cobro por Ventas - Elaborado por David Thompson\n")
 
#Declaracion de Variables
 
cantArt=1
numArt=0
precioArt=0
delivery=""
subTotal=1
cargoDelivery=0
compraTotal=0
itbm=0
montototal=0
 
#Captura de Valores
 
cantArt = int (input("Introduzca la Cantidad de Articulos a comprar: "))
 
#Calculos y Procesos
print("Captura de los Precios de los Productos")
print("-----------------------------------------------")
 
for numArt in range(0, cantArt, 1) :
    numArtCont= str(numArt + 1)
    precioArt= float (input(f"    Articulo No.{numArtCont}: "))
    subTotal = subTotal + precioArt
print("--------------------------------------------------")
delivery= input ("¿Desea Recibir su compra por Delivery ? (S/N):").upper()
if delivery=="S":    
    cargoDelivery = subTotal * 0.2
else:
    cargoDelivery =0
compraTotal = subTotal + cargoDelivery 
itbm= compraTotal * 0.07
montototal = compraTotal + itbm

subTotal = round(subTotal,2)
cargoDelivery = round(cargoDelivery,2)
compraTotal= round(compraTotal,2)
itbm= round(itbm,2)
montototal= round(montototal,2)
 
#Retorno de Resultados
print("EStado de Cuenta")
print("--------------------------------------------------------")
print("   El valor de su compra es de: ",subTotal)
print("   El cargo por Entrega a Domicilio es de: ",cargoDelivery)
print("   El valor Total de su compra es de: ",compraTotal)
print("   El monto de ITBM de su compra es de: ",itbm)
print("   El monto a pagar por su compra es de: ",montototal)
print("--------------------------------------------------------")
print("Proceso de compra Finalizado")
 
 