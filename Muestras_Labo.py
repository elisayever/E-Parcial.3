#Lista de muestras
muestras_lab = []

while True:
    print("   Sistema de Muestras de Laboratorio")
    print("1. Registrar nueva muestra")
    print("2. Buscar y gestionar muestra")
    print("3. Salir")

    opcion = input("Seleccione una opcion: ")

    if opcion == "3":
        print("Finalizando el sistema.")
        break

def registrar_muestra():
    codigo = input("Ingrese el codigo de la muestra: ").strip().upper()
    paciente = input("Ingrese nombre del paciente: ").strip().title()
    temperatura = float(input("Ingrese la temperatura de la muestra (°C): "))

    if temperatura < 2 or temperatura > 8:
        estado = "RECHAZADA"
    else: 
        estado = "ACEPTADA"
    
    registro = f"{codigo} - {paciente} - {estado}"
    muestras_lab.append(registro)
    print("Muestra registrada: {registro}\n")

#Menu para gestionar muestras
if opcion == "1":
    registrar_muestra()