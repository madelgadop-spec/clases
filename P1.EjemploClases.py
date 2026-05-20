#definir la clase clientes

class Clientes:
    def __init__(self, idcliente, nombre, sexo, direccion, telefono, correo):
        self.idcliente = idcliente
        self.nombre = nombre
        self.sexo = sexo
        self.direccion = direccion
        self.correo = correo
        self.estatus = True
        
#agregar un método para cambiar el estatus de un cliente a false    
    def baja(self):
        self.estatus = False
        print("El cliente", self.nombre, "se ha dado de baja.")
        
#definir una instancia de la clase clientes
registro1 = Clientes(1, "Martha Alicia", "Mujer", "Las Flores #20", 
                     "477256398","marthad325@gmail.com")
registro2 = Clientes(2, "Juan Pérez", "Hombre", "Miraflores #125", 
                     "477256321","juanperez@gmail.com")
registro3 = Clientes(3, "Silvia Morales", "Mujer", "La Escondida #253", 
                     "477256398","silviamorales@gmail.com")

#imprimir el tipo de variable y los datos del registros 
print(type(registro1))
print(registro1.idcliente, registro1.nombre, registro1.sexo, 
      registro1.direccion, registro1.correo, registro1.estatus)
print(registro2.idcliente, registro2.nombre, registro2.sexo, 
      registro2.direccion, registro2.correo, registro2.estatus)
print(registro3.idcliente, registro3.nombre, registro3.sexo, 
      registro3.direccion, registro3.correo, registro3.estatus)

#llamar al método baja
registro1.baja() 

      



