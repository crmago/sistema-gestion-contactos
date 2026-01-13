from models import Contacto
from manager import GestionContactos

def ejecutar():
    gestion = GestionContactos()
    
    while True:
        print("\n--- GESTIÓN DE CONTACTOS ---")
        print("1. Agregar | 2. Listar | 3. Buscar | 4. Eliminar | 5. Salir")
        opcion = input("Seleccione: ")

        if opcion == "1":
            n = input("Nombre: "); t = input("Tel: "); e = input("Email: "); d = input("Dir: ")
            gestion.registrar(Contacto(n, t, e, d))
            print("✅ Guardado.")
        elif opcion == "2":
            for c in gestion.obtener_todos():
                print(f"👤 {c['nombre']} - 📞 {c['telefono']}")
        elif opcion == "3":
            res = gestion.buscar(input("Buscar nombre/tel: "))
            for r in res: print(f"🔍 Encontrado: {r['nombre']}")
        elif opcion == "4":
            if gestion.eliminar(input("Nombre/Tel a eliminar: ")):
                print("🗑️ Eliminado.")
            else: print("❌ No encontrado.")
        elif opcion == "5":
            break

if __name__ == "__main__":
    ejecutar()