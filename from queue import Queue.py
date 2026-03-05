from queue import Queue
import random

class Cola:
    
    # Constructor
    def __init__(self):
        self.cola = Queue()
        print("Cola creada correctamente.")

    # Está vacía
    def esta_vacia(self):
        return self.cola.empty()

    # Agregar elemento
    def agregar(self, elemento):
        self.cola.put(elemento)
        print(f"Elemento {elemento} agregado a la cola.")

    # Eliminar elemento (del frente)
    def eliminar(self):
        if not self.esta_vacia():
            eliminado = self.cola.get()
            print(f"Elemento {eliminado} eliminado de la cola.")
            return eliminado
        else:
            print("La cola está vacía.")
            return None

    # Mostrar el primer elemento (Frente)
    def mostrar_frente(self):
        if not self.esta_vacia():
            return self.cola.queue[0]
        else:
            return "La cola está vacía."

    # Mostrar el último elemento (Final)
    def mostrar_final(self):
        if not self.esta_vacia():
            return self.cola.queue[-1]
        else:
            return "La cola está vacía."

    # Mostrar los datos de la cola
    def mostrar_cola(self):
        if not self.esta_vacia():
            return list(self.cola.queue)
        else:
            return "La cola está vacía."

    # Contar número de elementos
    def contar_elementos(self):
        return self.cola.qsize()

    # Encontrar número mayor
    def numero_mayor(self):
        if not self.esta_vacia():
            return max(self.cola.queue)
        else:
            return "La cola está vacía."

    # Copiar elementos a otra cola
    def copiar_cola(self):
        nueva_cola = Cola()
        for elemento in self.cola.queue:
            nueva_cola.agregar(elemento)
        return nueva_cola

    # Mezclar los elementos de la cola
    def mezclar(self):
        if not self.esta_vacia():
            lista = list(self.cola.queue)
            random.shuffle(lista)
            self.cola = Queue()
            for elemento in lista:
                self.cola.put(elemento)
            print("Elementos mezclados.")
        else:
            print("La cola está vacía.")

    # Destructor
    def __del__(self):
        print("Cola destruida.")


# =======================
# PRUEBA DEL PROGRAMA
# =======================

if __name__ == "__main__":
    
    cola1 = Cola()

    cola1.agregar(10)
    cola1.agregar(5)
    cola1.agregar(20)
    cola1.agregar(15)

    print("¿Está vacía?", cola1.esta_vacia())
    print("Frente:", cola1.mostrar_frente())
    print("Final:", cola1.mostrar_final())
    print("Elementos:", cola1.mostrar_cola())
    print("Cantidad:", cola1.contar_elementos())
    print("Número mayor:", cola1.numero_mayor())

    cola1.eliminar()
    print("Después de eliminar:", cola1.mostrar_cola())

    cola2 = cola1.copiar_cola()
    print("Cola copiada:", cola2.mostrar_cola())

    cola1.mezclar()
    print("Cola mezclada:", cola1.mostrar_cola())