class Contacto:
    def __init__(self, nombre, telefono, correo, direccion):
        # Usamos __ para aplicar ENCAPSULAMIENTO (atributos privados)
        self.__nombre = nombre
        self.__telefono = telefono
        self.__correo = correo
        self.__direccion = direccion

    # Getters para acceder a los datos de forma segura
    @property
    def nombre(self): return self.__nombre

    @property
    def telefono(self): return self.__telefono

    @property
    def correo(self): return self.__correo

    @property
    def direccion(self): return self.__direccion

    def to_dict(self):
        """Convierte el objeto a diccionario (Requerimiento Técnico)"""
        return {
            "nombre": self.__nombre,
            "telefono": self.__telefono,
            "correo": self.__correo,
            "direccion": self.__direccion
        }