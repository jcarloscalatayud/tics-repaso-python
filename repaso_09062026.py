# -*- coding: utf-8 -*-
"""
Created on Tue Jun  9 18:46:09 2026

@author: Juank
"""

class Persona:
    def __init__(self, nombre, dni):
        self.nombre = nombre
        self.dni = dni
        
    def mostrar_datos(self):
        print("Nombre: ", self.nombre)
        print("Dni: ", self.dni)
        
class Empleado(Persona):
    def __init__(self, nombre, dni, legajo, sueldo, antecedente):
        super().__init__(nombre, dni)
        self.legajo = legajo
        self.sueldo = sueldo
        self.antecedente = antecedente
        
    def mostrar_datos(self):
        super().mostrar_datos()
        print("legajo: ", self.legajo)
        print("Sueldo: ", self.sueldo)
        print("Antecedente: ", self.antecedente)
        
    def modificar_sueldo(self, monto):
        if(self.sueldo + monto)>=0 and (self.sueldo + monto) < 1700:
            self.sueldo = self.sueldo + monto
            
class Prestamo:
    def __init__(self, codigo, descripcion):
        self.codigo = codigo
        self.descripcion = descripcion
        
    def validar_prestamo(self, a):
        if a == 1:
            print("1-Aceptada")
        elif a == 2:
            print("2-En espera")
        elif a == 3:
            print("3-Rechazada")
        else:
            print("Valor incorrecto de antecedente!")


p1 = Persona("Julian", "456790")
p1.mostrar_datos()

e1 = Empleado("Lautaro", "39893939", "F-34", 970, 3)
e1.mostrar_datos()
e1.modificar_sueldo(1300)
e1.mostrar_datos()

prestamo1 = Prestamo(1, "Prestamo personal")
prestamo1.validar_prestamo(e1.antecedente)