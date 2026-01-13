class GestionContactos:
    def __init__(self):
        # Lista de diccionarios (Requerimiento Técnico)
        self.__contactos = []

    def registrar(self, contacto_obj):
        self.__contactos.append(contacto_obj.to_dict())
        return True

    def obtener_todos(self):
        return self.__contactos

    def buscar(self, termino):
        """Busca por nombre o teléfono (insensible a mayúsculas)"""
        termino = termino.lower()
        return [c for c in self.__contactos 
                if termino in c['nombre'].lower() or termino in c['telefono']]

    def eliminar(self, criterio):
        original_len = len(self.__contactos)
        self.__contactos = [c for c in self.__contactos 
                            if c['nombre'].lower() != criterio.lower() 
                            and c['telefono'] != criterio]
        return len(self.__contactos) < original_len