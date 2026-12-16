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
        for i, agenda in enumerate(self.opciones, start=1):
            print(f"{i}. {agenda}")

    def guardar_actividades(self):
        actividad_a_guardar = input("Digita la actividad que deseas guardar").strip()

        if  len(actividad_a_guardar) <1:
            print("No escribiste ninguna actividad para almacenar")
            return
        
        self.lista_actividades_sin_completar.append(actividad_a_guardar)

    def mostrar_lista_sin_completar(self):
        if (self.lista_actividades_sin_completar):
            for i, etiqueta in enumerate(self.lista_actividades_sin_completar,
                                          start=1):
                print(f"{i}. {etiqueta}")
        else:
         print("Aún no se ha agregado algún elemento a la lista")

    def pasar_elementos(self):
        cambiar = -1
        if not self.lista_actividades_sin_completar:
            print("La lista aún se encuentra vacia")
            return 
    
        for i, lista in enumerate(self.lista_actividades_sin_completar,
                                  start = 1):
            print(f"{i}. {lista}")

        while True:
            cambiar = -1
            try:
                cambiar = (int(input("digita el numero de la actividad que deseas cambiar"))) -1
            except ValueError:
                print("No digitaste un numero")
                continue
            if cambiar <0 or cambiar >= (len(self.lista_actividades_sin_completar)):
                print("Ese elemento no estaba entre las opciones")
                continue
            break


        actividad=  self.lista_actividades_sin_completar.pop(cambiar)
        self.lista_actividades_completadas.append(actividad)
        print(f"Se ha guardado {actividad} en la lista de actividades completadas")

    def eliminar_actividades(self):
        print("deseas borrar elementos de la lista ")
        print("1. Sin completar")
        print("2. Completadas")

        while True:
            try:
                respuesta = int(input("digita la opcion que esperas"))
                
            except ValueError:
                print("Esas no eran las opciones que tenías")
                continue

            if respuesta >2 or respuesta <1:
                print("Escogiste elementos fuera del rango")   
                continue
            break 

        if respuesta ==1:
            lista = self.lista_actividades_sin_completar
            print("Escogiste la de sin completar")
            
        elif respuesta:
            lista = self.lista_actividades_completadas
            print("Escogiste la completada")
        if not lista:
            print("La lista esta vacia")
            return

        for i, actividad in enumerate(lista, start=1):
            print(f"{i}. {actividad}")

        while True:
            try:
                eliminar = int(input("Digita el número de la actividad que deseas eliminar: ")) - 1
            except ValueError:
                print("No digitaste un número")
                continue

            if eliminar <0 or eliminar >= len(lista):
                print("se sale del rango")
                continue
            break

        borrar = lista.pop(eliminar)
        print(f"Se ha eliminado '{borrar}'")

        




            

             

            

            
