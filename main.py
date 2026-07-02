from clases.fumigacion import Fumigacion
from clases.fotografia import FotografiaAerea
from clases.vigilancia import Vigilancia
from clases.entrega import EntregaMedicamentos
from clases.rescate import RescatePersona
from menu import mostrar_menu

def play():
    while True:
        mostrar_menu()
        opcion = input()
        if(opcion == "6"):
            print("saliendo del programa...")
            break
        elif opcion in ["1", "2", "3", "4", "5", "6"]:
            # este es el bloque donde vamos a ejecutar de acuerdo a la opcion elegida
            if opcion == "1":
                codigo = input("Codigo: ")
                cliente = input("cliente: ")
                piloto = input("piloto: ")
                peso = input("peso: ")
                destino = input("destino:")
                entrega = EntregaMedicamentos(codigo, cliente, piloto, peso, destino)
                entrega.ejecutar()
            elif opcion == "2":
                codigo = input("Codigo: ")
                cliente = input("cliente: ")
                piloto = input("piloto: ")
                zona = input("zona: ")
                direccion = input("direccion: ")
                vigilancia = Vigilancia(codigo, cliente, piloto, zona, direccion)
                vigilancia.ejecutar()
            elif opcion == "3":
                codigo = input("Codigo: ")
                cliente = input("cliente: ")
                piloto = input("piloto: ")
                cantidad = input("cantidad: ")
                resolucion = input("resolucion: ")
                fotografia = FotografiaAerea(codigo, cliente, piloto, cantidad, resolucion)
                fotografia.ejecutar()
            elif opcion == "4":
                codigo = input("Codigo: ")
                cliente = input("cliente: ")
                piloto = input("piloto: ")
                hectareas = input("hectareas: ")
                tipo_fertil = input("tipo de fertilizante: ")
                fumigacion = Fumigacion(codigo, cliente, piloto, hectareas, tipo_fertil)
                fumigacion.ejecutar()
            elif opcion == "5":
                codigo = input("Codigo: ")
                cliente = input("cliente: ")
                piloto = input("piloto: ")
                persona = input("persona a rescatar: ")
                ubicacion = input("ubicacion de la persona: ")
                rescate = RescatePersona(codigo, cliente, piloto, persona, ubicacion)
                rescate.ejecutar()
        else:
            print("opcion no valida")

play()