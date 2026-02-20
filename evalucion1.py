class hotel: 
    def __init__ (self, cedula ,nombre, numero_habitacion): 
        self.cedula = cedula 
        self.nombre = nombre 
        self.numero_habitacion = numero_habitacion
        self .siguiente = None


 
class Habitaciones:
    def __init__(self):
        self.cabeza = None
		
     def agregarhabitacion(self, cedula, nombre, numero_habitacion):
        nuevo_nodo = hotel(cedula, nombre, numero_habitacion)  
		actual = self.cabeza
        if self.cabeza is None:
            self.cabeza = nuevo_nodo
        else:
            while actual.siguiente is not None:
                actual = actual.siguiente
            actual.siguiente = nuevo_nodo
         

    def buscarhabitacion(self, numero_habitacion):
        actual = self.cabeza
        while actual is not None:
            if actual.numero_habitacion == numero_habitacion:
                return actual
            actual = actual.siguiente
        return None
    
    def eliminarhabitacion(self, numero_habitacion):
        actual = self.cabeza
        anterior = None
        while actual is not None:
            if actual.numero_habitacion == numero_habitacion:
                if anterior is None:
                    self.cabeza = actual.siguiente
                else:
                    anterior.siguiente = actual.siguiente
                return True
            anterior = actual
            actual = actual.siguiente
        return False







