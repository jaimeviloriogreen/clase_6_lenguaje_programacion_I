import tkinter as tk
from tkinter import ttk

class App(tk.Tk):
    users: list[tuple[str, str, int]] = [
        ("Juan", "Rodríguez", 25),
        ("Ana", "Soto", 18),
        ("Luis", "Pérez", 14),
    ]

    def __init__(self) -> None:
        super().__init__()

        self.title("Tkinter con POO")
        self.geometry("500x500")
        self.resizable(False, False)

        # Aquí creo los widgets
        self.create_widgets()

    def create_widgets(self) -> None:
        label_nombre = tk.Label(self, text="Ingresa tu nombre")
        label_nombre.pack()

        self.entry_nombre = tk.Entry(self)
        self.entry_nombre.pack()

        label_apellido = tk.Label(self, text="Ingresa tu Apellido")
        label_apellido.pack()

        self.entry_apellido = tk.Entry(self)
        self.entry_apellido.pack()

        label_edad = tk.Label(self, text="Ingresa tu Edad")
        label_edad.pack()

        self.entry_edad = tk.Entry(self)
        self.entry_edad.pack()

        button = tk.Button(self, text="Registrar usuario",
                           command=self.get_full_name)
        button.pack()

        # ? ===  Jerarquía
        # tree = ttk.Treeview()
        # parent = tree.insert("", "end", text="Padre")
        # tree.insert(parent, "end", text="Hijo 1")
        # tree.insert(parent, "end", text="Hijo 2")
        # tree.pack()

        # ? === Tabulación
        tree = ttk.Treeview(self, columns=(
            "nombre", "apellido", "edad"), show="headings")

        tree.column("nombre", anchor="center", width=150)
        tree.column("apellido", anchor="center", width=150)
        tree.column("edad", anchor="center", width=150)

        tree.heading("nombre", text="Nombre")
        tree.heading("apellido", text="Apellido")
        tree.heading("edad", text="Edad")

        for user in self.users:
            tree.insert("", "end", values=user)

        # tree.insert("", "end", values=("Juan", "Rodríguez", 25))
        # tree.insert("", "end", values=("Ana", "Soto", 18))
        # tree.insert("", "end", values=("Luis", "Pérez", 14))

        tree.pack()

    def get_full_name(self):
        nombre: str = self.entry_nombre.get()
        apellido: str = self.entry_apellido.get()
        edad: int = int(self.entry_edad.get())

        print(f"Mi nombre completo es {nombre} {apellido}")
        print(f"Mi edad es {edad}")


if __name__ == "__main__":
    app = App()
    app.mainloop()
