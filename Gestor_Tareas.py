class Gestor():
    def __init__(self):
        self.lista_actividades_sin_completar = []
        self.lista_actividades_completadas = []
        self.opciones = ["Guardar Actividad",
                         "Mostrar actividades",
                         "Borrar actividades",
                         "Actividades completadas",
                         "Actividades sin completar"
        ]

    def mostrar_opciones(self):
        for i, agenda in enumerate(self.opciones):
            print(f"{i+1}. {agenda}")

    def guardar_actividades(self):
        actividad_a_guardar = input("Digita la actividad que deseas guardar").strip()
        if  len(actividad_a_guardar) <1:
            print("No escribiste ninguna actividad para almacenar")
            return
        self.lista_actividades_sin_completar.append(actividad_a_guardar)

    def mostrar_lista_sin_completar(self):
        if (self.lista_actividades_sin_completar):
            for i, etiqueta in enumerate(self.lista_actividades_sin_completar, start=1):
                print(f"{i}. {etiqueta}")
        else:
         print("No puedes mostrar una lista con elementos vacios")


            
