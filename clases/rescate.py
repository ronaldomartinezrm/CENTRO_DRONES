from clases.mision import Mision

class RescatePersona(Mision):
    def __init__(self, codigo, cliente, piloto, persona, ubicacion):
        super().__init__(codigo, cliente, piloto)
        self.persona = persona
        self.ubicacion = ubicacion
    
    def ejecutar(self):
        self.mostrar_informacion()
        print("ejecutando la mision")
        print("mision de fumigar terminada")