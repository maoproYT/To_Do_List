class Gestor():
    def __init__(self):
        self.lista_Actividades = []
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
