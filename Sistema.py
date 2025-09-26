import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3

class Login:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Login")
        self.root.geometry("300x250")
        self.root.resizable(False, False)

        self.crear_tabla_usuarios()

        # Use a frame for padding and layout
        frame = ttk.Frame(self.root, padding="20 20 20 20")
        frame.grid(row=0, column=0, sticky=(tk.N, tk.W, tk.E, tk.S))

        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)

        # Labels and entries with grid layout
        ttk.Label(frame, text="Usuario:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.usuario_entry = ttk.Entry(frame, width=25)
        self.usuario_entry.grid(row=0, column=1, pady=5)

        ttk.Label(frame, text="Contraseña:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.contraseña_entry = ttk.Entry(frame, width=25, show="*")
        self.contraseña_entry.grid(row=1, column=1, pady=5)

        # Buttons in a frame
        button_frame = ttk.Frame(frame)
        button_frame.grid(row=2, column=0, columnspan=2, pady=15)

        self.login_button = ttk.Button(button_frame, text="Login", command=self.verificar_credenciales)
        self.login_button.grid(row=0, column=0, padx=5)

        self.registrar_button = ttk.Button(button_frame, text="Registrar", command=self.registrar_usuario)
        self.registrar_button.grid(row=0, column=1, padx=5)

    def crear_tabla_usuarios(self):
        try:
            conn = sqlite3.connect('colegio.db')
            cursor = conn.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS usuarios (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    usuario TEXT NOT NULL,
                    contraseña TEXT NOT NULL
                )
            """)
            conn.commit()
            conn.close()
            print("Tabla usuarios creada correctamente")
        except sqlite3.Error as err:
            messagebox.showerror("Error de Conexión", f"No se pudo conectar a la base de datos: {err}")
            exit(1)

    def verificar_credenciales(self):
        usuario = self.usuario_entry.get()
        contraseña = self.contraseña_entry.get()

        try:
            conn = sqlite3.connect('colegio.db')
            cursor = conn.cursor()
            query = "SELECT * FROM usuarios WHERE usuario = ? AND contraseña = ?"
            cursor.execute(query, (usuario, contraseña))
            resultado = cursor.fetchone()
            if resultado:
                self.root.destroy()
                app = SistemaGestionEscolar()
                app.run()
            else:
                messagebox.showerror("Error", "Credenciales incorrectas")
        except sqlite3.Error as err:
            messagebox.showerror("Error", f"No se pudo conectar a la base de datos: {err}")

    def registrar_usuario(self):
        ventana_registro = tk.Toplevel(self.root)
        ventana_registro.title("Registro de usuario")
        ventana_registro.geometry("300x250")
        ventana_registro.resizable(False, False)

        frame = ttk.Frame(ventana_registro, padding="20 20 20 20")
        frame.grid(row=0, column=0, sticky=(tk.N, tk.W, tk.E, tk.S))

        ttk.Label(frame, text="Usuario:").grid(row=0, column=0, sticky=tk.W, pady=5)
        usuario_entry = ttk.Entry(frame, width=25)
        usuario_entry.grid(row=0, column=1, pady=5)

        ttk.Label(frame, text="Contraseña:").grid(row=1, column=0, sticky=tk.W, pady=5)
        contraseña_entry = ttk.Entry(frame, width=25, show="*")
        contraseña_entry.grid(row=1, column=1, pady=5)

        ttk.Label(frame, text="Confirmar contraseña:").grid(row=2, column=0, sticky=tk.W, pady=5)
        confirmar_contraseña_entry = ttk.Entry(frame, width=25, show="*")
        confirmar_contraseña_entry.grid(row=2, column=1, pady=5)

        def guardar_usuario():
            if contraseña_entry.get() == confirmar_contraseña_entry.get():
                try:
                    conn = sqlite3.connect('colegio.db')
                    cursor = conn.cursor()
                    query = "INSERT INTO usuarios (usuario, contraseña) VALUES (?, ?)"
                    cursor.execute(query, (usuario_entry.get(), contraseña_entry.get()))
                    conn.commit()
                    messagebox.showinfo("Éxito", "Usuario creado correctamente")
                    ventana_registro.destroy()
                except sqlite3.Error as err:
                    messagebox.showerror("Error", f"No se pudo crear el usuario: {err}")
            else:
                messagebox.showerror("Error", "Las contraseñas no coinciden")

        guardar_button = ttk.Button(frame, text="Guardar", command=guardar_usuario)
        guardar_button.grid(row=3, column=0, columnspan=2, pady=10)

    def run(self):
        self.root.mainloop()

class SistemaGestionEscolar:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Sistema de Gestión De Calificaciones")
        self.root.geometry("900x650")
        self.root.resizable(True, True)

        self.conectar_base_datos()

        self.crear_pestanas()

    def conectar_base_datos(self):
        try:
            self.conn = sqlite3.connect('colegio.db')
            self.cursor = self.conn.cursor()

            # Crear tabla de usuarios si no existe
            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS usuarios (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    usuario TEXT NOT NULL,
                    contraseña TEXT NOT NULL
                )
            """)

            # Crear tabla de estudiantes si no existe
            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS estudiantes (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    documento INTEGER NOT NULL,
                    nombre TEXT NOT NULL,
                    apellido TEXT NOT NULL,
                    curso TEXT NOT NULL,
                    telefono TEXT NOT NULL,
                    correo TEXT NOT NULL
                )
            """)

            # Crear tabla de notas si no existe
            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS notas (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    documento INTEGER NOT NULL,
                    periodo TEXT NOT NULL,
                    materia TEXT NOT NULL,
                    nota TEXT NOT NULL,
                    FOREIGN KEY (documento) REFERENCES estudiantes(documento)
                )
            """)

            self.conn.commit()
            print("Tablas creadas correctamente")
        except sqlite3.Error as err:
            messagebox.showerror("Error de Conexión", f"No se pudo conectar a la base de datos: {err}")
            exit(1)

    def crear_pestanas(self):
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill="both", expand=True, padx=10, pady=10)

        self.pestana_estudiantes = ttk.Frame(self.notebook, padding="10 10 10 10")
        self.notebook.add(self.pestana_estudiantes, text="Estudiantes")

        self.pestana_notas = ttk.Frame(self.notebook, padding="10 10 10 10")
        self.notebook.add(self.pestana_notas, text="Notas")

        # Configure grid weights for resizing
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        self.notebook.grid(sticky="nsew")

        self.configurar_pestana_estudiantes()
        self.configurar_pestana_notas()

    def configurar_pestana_estudiantes(self):
        # Search entry with padding
        search_frame = ttk.Frame(self.pestana_estudiantes)
        search_frame.pack(fill="x", pady=5)
        self.entry_busqueda_estudiante = ttk.Entry(search_frame, width=30)
        self.entry_busqueda_estudiante.pack(side="left", padx=(0, 5))
        self.button_buscar_estudiante = ttk.Button(search_frame, text="Buscar Estudiante", command=self.buscar_estudiante)
        self.button_buscar_estudiante.pack(side="left")

        # Treeview with scrollbar
        tree_frame = ttk.Frame(self.pestana_estudiantes)
        tree_frame.pack(fill="both", expand=True, pady=5)

        self.tabla_estudiantes = ttk.Treeview(
            tree_frame,
            columns=("Documento", "Nombre", "Apellido", "Curso", "Teléfono", "Correo"),
            show="headings",
            selectmode="browse"
        )
        for col in ("Documento", "Nombre", "Apellido", "Curso", "Teléfono", "Correo"):
            self.tabla_estudiantes.heading(col, text=col)
            self.tabla_estudiantes.column(col, width=100, anchor="center")
        self.tabla_estudiantes.pack(side="left", fill="both", expand=True)

        scrollbar = ttk.Scrollbar(tree_frame, orient="vertical", command=self.tabla_estudiantes.yview)
        self.tabla_estudiantes.configure(yscroll=scrollbar.set)
        scrollbar.pack(side="right", fill="y")

        # Buttons frame
        button_frame = ttk.Frame(self.pestana_estudiantes)
        button_frame.pack(fill="x", pady=10)

        self.button_crear_estudiante = ttk.Button(button_frame, text="Crear Estudiante", command=self.crear_estudiante)
        self.button_crear_estudiante.pack(side="left", padx=5)

        self.button_editar_estudiante = ttk.Button(button_frame, text="Editar Estudiante", command=self.editar_estudiante)
        self.button_editar_estudiante.pack(side="left", padx=5)

        self.button_eliminar_estudiante = ttk.Button(button_frame, text="Eliminar Estudiante", command=self.eliminar_estudiante)
        self.button_eliminar_estudiante.pack(side="left", padx=5)

        self.button_limpiar_estudiante = ttk.Button(button_frame, text="Limpiar", command=self.limpiar_estudiante)
        self.button_limpiar_estudiante.pack(side="left", padx=5)

    def configurar_pestana_notas(self):
        # Search entry with padding
        search_frame = ttk.Frame(self.pestana_notas)
        search_frame.pack(fill="x", pady=5)
        self.entry_busqueda_nota = ttk.Entry(search_frame, width=30)
        self.entry_busqueda_nota.pack(side="left", padx=(0, 5))
        self.button_buscar_nota = ttk.Button(search_frame, text="Buscar Nota", command=self.buscar_nota)
        self.button_buscar_nota.pack(side="left")

        # Treeview with scrollbar
        tree_frame = ttk.Frame(self.pestana_notas)
        tree_frame.pack(fill="both", expand=True, pady=5)

        self.tabla_notas = ttk.Treeview(
            tree_frame,
            columns=("Documento", "Nombre", "Apellido", "Curso", "Periodo", "Materia", "Nota"),
            show="headings",
            selectmode="browse"
        )
        for col in ("Documento", "Nombre", "Apellido", "Curso", "Periodo", "Materia", "Nota"):
            self.tabla_notas.heading(col, text=col)
            self.tabla_notas.column(col, width=100, anchor="center")
        self.tabla_notas.pack(side="left", fill="both", expand=True)

        scrollbar = ttk.Scrollbar(tree_frame, orient="vertical", command=self.tabla_notas.yview)
        self.tabla_notas.configure(yscroll=scrollbar.set)
        scrollbar.pack(side="right", fill="y")

        # Buttons frame
        button_frame = ttk.Frame(self.pestana_notas)
        button_frame.pack(fill="x", pady=10)

        self.button_crear_nota = ttk.Button(button_frame, text="Crear Nota", command=self.crear_nota)
        self.button_crear_nota.pack(side="left", padx=5)

        self.button_editar_nota = ttk.Button(button_frame, text="Editar Nota", command=self.editar_nota)
        self.button_editar_nota.pack(side="left", padx=5)

        self.button_eliminar_nota = ttk.Button(button_frame, text="Eliminar Nota", command=self.eliminar_nota)
        self.button_eliminar_nota.pack(side="left", padx=5)

        self.button_limpiar_nota = ttk.Button(button_frame, text="Limpiar", command=self.limpiar_nota)
        self.button_limpiar_nota.pack(side="left", padx=5)

    def crear_estudiante(self):
        ventana_crear = tk.Toplevel(self.root)
        ventana_crear.title("Crear Estudiante")
        ventana_crear.geometry("340x350")
        ventana_crear.resizable(False, False)

        frame = ttk.Frame(ventana_crear, padding="20 20 20 20")
        frame.grid(row=0, column=0, sticky=(tk.N, tk.W, tk.E, tk.S))

        ttk.Label(frame, text="Documento:").grid(row=0, column=0, sticky=tk.W, pady=5)
        documento_entry = ttk.Entry(frame, width=30)
        documento_entry.grid(row=0, column=1, pady=5)

        ttk.Label(frame, text="Nombre:").grid(row=1, column=0, sticky=tk.W, pady=5)
        nombre_entry = ttk.Entry(frame, width=30)
        nombre_entry.grid(row=1, column=1, pady=5)

        ttk.Label(frame, text="Apellido:").grid(row=2, column=0, sticky=tk.W, pady=5)
        apellido_entry = ttk.Entry(frame, width=30)
        apellido_entry.grid(row=2, column=1, pady=5)

        ttk.Label(frame, text="Curso:").grid(row=3, column=0, sticky=tk.W, pady=5)
        curso_entry = ttk.Entry(frame, width=30)
        curso_entry.grid(row=3, column=1, pady=5)

        ttk.Label(frame, text="Teléfono:").grid(row=4, column=0, sticky=tk.W, pady=5)
        telefono_entry = ttk.Entry(frame, width=30)
        telefono_entry.grid(row=4, column=1, pady=5)

        ttk.Label(frame, text="Correo:").grid(row=5, column=0, sticky=tk.W, pady=5)
        correo_entry = ttk.Entry(frame, width=30)
        correo_entry.grid(row=5, column=1, pady=5)

        def guardar_estudiante():
            try:
                self.cursor.execute("""
                    INSERT INTO estudiantes (documento, nombre, apellido, curso, telefono, correo)
                    VALUES (?, ?, ?, ?, ?, ?)
                """, (documento_entry.get(), nombre_entry.get(), apellido_entry.get(), curso_entry.get(), telefono_entry.get(), correo_entry.get()))
                self.conn.commit()
                messagebox.showinfo("Éxito", "Estudiante creado correctamente")
                ventana_crear.destroy()
                self.cargar_estudiantes()
            except sqlite3.Error as err:
                messagebox.showerror("Error", f"No se pudo crear el estudiante: {err}")

        guardar_button = ttk.Button(frame, text="Guardar", command=guardar_estudiante)
        guardar_button.grid(row=6, column=0, columnspan=2, pady=10)

    def editar_estudiante(self):
        seleccionado = self.tabla_estudiantes.selection()
        if not seleccionado:
            messagebox.showerror("Error", "Por favor seleccione un estudiante")
            return

        estudiante = self.tabla_estudiantes.item(seleccionado)['values']

        ventana_editar = tk.Toplevel(self.root)
        ventana_editar.title("Editar Estudiante")
        ventana_editar.geometry("340x350")
        ventana_editar.resizable(False, False)

        frame = ttk.Frame(ventana_editar, padding="20 20 20 20")
        frame.grid(row=0, column=0, sticky=(tk.N, tk.W, tk.E, tk.S))

        ttk.Label(frame, text="Documento:").grid(row=0, column=0, sticky=tk.W, pady=5)
        documento_entry = ttk.Entry(frame, width=30)
        documento_entry.insert(0, estudiante[0])
        documento_entry.grid(row=0, column=1, pady=5)

        ttk.Label(frame, text="Nombre:").grid(row=1, column=0, sticky=tk.W, pady=5)
        nombre_entry = ttk.Entry(frame, width=30)
        nombre_entry.insert(0, estudiante[1])
        nombre_entry.grid(row=1, column=1, pady=5)

        ttk.Label(frame, text="Apellido:").grid(row=2, column=0, sticky=tk.W, pady=5)
        apellido_entry = ttk.Entry(frame, width=30)
        apellido_entry.insert(0, estudiante[2])
        apellido_entry.grid(row=2, column=1, pady=5)

        ttk.Label(frame, text="Curso:").grid(row=3, column=0, sticky=tk.W, pady=5)
        curso_entry = ttk.Entry(frame, width=30)
        curso_entry.insert(0, estudiante[3])
        curso_entry.grid(row=3, column=1, pady=5)

        ttk.Label(frame, text="Teléfono:").grid(row=4, column=0, sticky=tk.W, pady=5)
        telefono_entry = ttk.Entry(frame, width=30)
        telefono_entry.insert(0, estudiante[4])
        telefono_entry.grid(row=4, column=1, pady=5)

        ttk.Label(frame, text="Correo:").grid(row=5, column=0, sticky=tk.W, pady=5)
        correo_entry = ttk.Entry(frame, width=30)
        correo_entry.insert(0, estudiante[5])
        correo_entry.grid(row=5, column=1, pady=5)

        def guardar_cambios():
            try:
                self.cursor.execute("""
                    UPDATE estudiantes SET documento = ?, nombre = ?, apellido = ?, curso = ?, telefono = ?, correo = ?
                    WHERE documento = ?
                """, (documento_entry.get(), nombre_entry.get(), apellido_entry.get(), curso_entry.get(), telefono_entry.get(), correo_entry.get(), estudiante[0]))
                self.conn.commit()
                messagebox.showinfo("Éxito", "Estudiante actualizado correctamente")
                ventana_editar.destroy()
                self.cargar_estudiantes()
            except sqlite3.Error as err:
                messagebox.showerror("Error", f"No se pudo actualizar el estudiante: {err}")

        guardar_button = ttk.Button(frame, text="Guardar Cambios", command=guardar_cambios)
        guardar_button.grid(row=6, column=0, columnspan=2, pady=10)

    def eliminar_estudiante(self):
        seleccionado = self.tabla_estudiantes.selection()
        if not seleccionado:
            messagebox.showerror("Error", "Por favor seleccione un estudiante")
            return

        estudiante = self.tabla_estudiantes.item(seleccionado)['values']

        confirmar = messagebox.askyesno("Confirmar", "¿Está seguro de que desea eliminar este estudiante?")
        if confirmar:
            try:
                self.cursor.execute("DELETE FROM estudiantes WHERE documento = ?", (estudiante[0],))
                self.conn.commit()
                messagebox.showinfo("Éxito", "Estudiante eliminado correctamente")
                self.cargar_estudiantes()
            except sqlite3.Error as err:
                messagebox.showerror("Error", f"No se pudo eliminar el estudiante: {err}")

    def limpiar_estudiante(self):
        self.entry_busqueda_estudiante.delete(0, tk.END)
        self.cargar_estudiantes()

    def buscar_estudiante(self):
        texto_busqueda = self.entry_busqueda_estudiante.get()

        for item in self.tabla_estudiantes.get_children():
            self.tabla_estudiantes.delete(item)

        self.cursor.execute("SELECT * FROM estudiantes WHERE nombre LIKE ? OR apellido LIKE ?", (f"%{texto_busqueda}%", f"%{texto_busqueda}%"))
        estudiantes = self.cursor.fetchall()

        for estudiante in estudiantes:
            self.tabla_estudiantes.insert('', 'end', values=(
                estudiante[1],
                estudiante[2],
                estudiante[3],
                estudiante[4],
                estudiante[5],
                estudiante[6]
            ))

    def crear_nota(self):
        self.ventana_crear = tk.Toplevel(self.root)
        self.ventana_crear.title("Crear Nota")
        self.ventana_crear.geometry("340x350")
        self.ventana_crear.resizable(False, False)

        frame = ttk.Frame(self.ventana_crear, padding="20 20 20 20")
        frame.grid(row=0, column=0, sticky=(tk.N, tk.W, tk.E, tk.S))

        ttk.Label(frame, text="Documento del Estudiante:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.documento_entry = ttk.Entry(frame, width=30)
        self.documento_entry.grid(row=0, column=1, pady=5)

        ttk.Label(frame, text="Nombre:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.nombre_entry = ttk.Entry(frame, width=30, state="readonly")
        self.nombre_entry.grid(row=1, column=1, pady=5)

        ttk.Label(frame, text="Apellido:").grid(row=2, column=0, sticky=tk.W, pady=5)
        self.apellido_entry = ttk.Entry(frame, width=30, state="readonly")
        self.apellido_entry.grid(row=2, column=1, pady=5)

        ttk.Label(frame, text="Periodo:").grid(row=3, column=0, sticky=tk.W, pady=5)
        self.periodo_entry = ttk.Entry(frame, width=30)
        self.periodo_entry.grid(row=3, column=1, pady=5)

        ttk.Label(frame, text="Materia:").grid(row=4, column=0, sticky=tk.W, pady=5)
        self.materia_entry = ttk.Entry(frame, width=30)
        self.materia_entry.grid(row=4, column=1, pady=5)

        ttk.Label(frame, text="Nota:").grid(row=5, column=0, sticky=tk.W, pady=5)
        self.nota_entry = ttk.Entry(frame, width=30)
        self.nota_entry.grid(row=5, column=1, pady=5)

        verificar_button = ttk.Button(frame, text="Verificar Estudiante", command=self.verificar_estudiante)
        verificar_button.grid(row=6, column=0, columnspan=2, pady=10)

        guardar_button = ttk.Button(frame, text="Guardar", command=self.guardar_nota)
        guardar_button.grid(row=7, column=0, columnspan=2, pady=10)

    def verificar_estudiante(self):
        documento = self.documento_entry.get()
        if not documento:
            messagebox.showerror("Error", "Por favor ingrese el documento del estudiante")
            return

        try:
            self.cursor.execute("SELECT nombre, apellido FROM estudiantes WHERE documento = ?", (documento,))
            estudiante = self.cursor.fetchone()
            if estudiante:
                self.nombre_entry.config(state="normal")
                self.nombre_entry.delete(0, tk.END)
                self.nombre_entry.insert(0, estudiante[0])
                self.nombre_entry.config(state="readonly")

                self.apellido_entry.config(state="normal")
                self.apellido_entry.delete(0, tk.END)
                self.apellido_entry.insert(0, estudiante[1])
                self.apellido_entry.config(state="readonly")
            else:
                messagebox.showerror("Error", "El estudiante no existe")
        except sqlite3.Error as err:
            messagebox.showerror("Error", f"No se pudo verificar el estudiante: {err}")

    def guardar_nota(self):
        documento = self.documento_entry.get()
        periodo = self.periodo_entry.get()
        materia = self.materia_entry.get()
        nota = self.nota_entry.get()

        if not documento or not periodo or not materia or not nota:
            messagebox.showerror("Error", "Todos los campos son obligatorios")
            return

        try:
            self.cursor.execute("""
                INSERT INTO notas (documento, periodo, materia, nota)
                VALUES (?, ?, ?, ?)
            """, (documento, periodo, materia, nota))
            self.conn.commit()
            messagebox.showinfo("Éxito", "Nota creada correctamente")
            self.ventana_crear.destroy()
            self.cargar_notas()
        except sqlite3.Error as err:
            messagebox.showerror("Error", f"No se pudo crear la nota: {err}")

    def editar_nota(self):
        seleccionado = self.tabla_notas.selection()
        if not seleccionado:
            messagebox.showerror("Error", "Por favor seleccione una nota")
            return

        nota = self.tabla_notas.item(seleccionado)['values']

        ventana_editar = tk.Toplevel(self.root)
        ventana_editar.title("Editar Nota")
        ventana_editar.geometry("340x350")
        ventana_editar.resizable(False, False)

        frame = ttk.Frame(ventana_editar, padding="20 20 20 20")
        frame.grid(row=0, column=0, sticky=(tk.N, tk.W, tk.E, tk.S))

        ttk.Label(frame, text="Documento del Estudiante:").grid(row=0, column=0, sticky=tk.W, pady=5)
        documento_entry = ttk.Entry(frame, width=30)
        documento_entry.insert(0, nota[0])
        documento_entry.grid(row=0, column=1, pady=5)

        ttk.Label(frame, text="Periodo:").grid(row=1, column=0, sticky=tk.W, pady=5)
        periodo_entry = ttk.Entry(frame, width=30)
        periodo_entry.insert(0, nota[4])
        periodo_entry.grid(row=1, column=1, pady=5)

        ttk.Label(frame, text="Materia:").grid(row=2, column=0, sticky=tk.W, pady=5)
        materia_entry = ttk.Entry(frame, width=30)
        materia_entry.insert(0, nota[5])
        materia_entry.grid(row=2, column=1, pady=5)

        ttk.Label(frame, text="Nota:").grid(row=3, column=0, sticky=tk.W, pady=5)
        nota_entry = ttk.Entry(frame, width=30)
        nota_entry.insert(0, nota[6])
        nota_entry.grid(row=3, column=1, pady=5)

        def guardar_cambios():
            try:
                self.cursor.execute("""
                    UPDATE notas SET documento = ?, periodo = ?, materia = ?, nota = ?
                    WHERE documento = ? AND periodo = ? AND materia = ?
                """, (documento_entry.get(), periodo_entry.get(), materia_entry.get(), nota_entry.get(), nota[0], nota[4], nota[5]))
                self.conn.commit()
                messagebox.showinfo("Éxito", "Nota actualizada correctamente")
                ventana_editar.destroy()
                self.cargar_notas()
            except sqlite3.Error as err:
                messagebox.showerror("Error", f"No se pudo actualizar la nota: {err}")

        guardar_button = ttk.Button(frame, text="Guardar Cambios", command=guardar_cambios)
        guardar_button.grid(row=4, column=0, columnspan=2, pady=10)

    def eliminar_nota(self):
        seleccionado = self.tabla_notas.selection()
        if not seleccionado:
            messagebox.showerror("Error", "Por favor seleccione una nota")
            return

        nota = self.tabla_notas.item(seleccionado)['values']

        confirmar = messagebox.askyesno("Confirmar", "¿Está seguro de que desea eliminar esta nota?")
        if confirmar:
            try:
                self.cursor.execute("DELETE FROM notas WHERE documento = ? AND periodo = ? AND materia = ?", (nota[0], nota[4], nota[5]))
                self.conn.commit()
                messagebox.showinfo("Éxito", "Nota eliminada correctamente")
                self.cargar_notas()
            except sqlite3.Error as err:
                messagebox.showerror("Error", f"No se pudo eliminar la nota: {err}")

    def limpiar_nota(self):
        self.entry_busqueda_nota.delete(0, tk.END)
        self.cargar_notas()

    def buscar_nota(self):
        texto_busqueda = self.entry_busqueda_nota.get()

        for item in self.tabla_notas.get_children():
            self.tabla_notas.delete(item)

        if texto_busqueda:
            try:
                self.cursor.execute("""
                    SELECT notas.documento, estudiantes.nombre, estudiantes.apellido, estudiantes.curso, notas.periodo, notas.materia, notas.nota
                    FROM notas
                    INNER JOIN estudiantes ON notas.documento = estudiantes.documento
                    WHERE notas.documento = ?
                """, (texto_busqueda,))
            except sqlite3.Error as err:
                messagebox.showerror("Error", f"No se pudo realizar la búsqueda: {err}")
                return
        else:
            try:
                self.cursor.execute("""
                    SELECT notas.documento, estudiantes.nombre, estudiantes.apellido, estudiantes.curso, notas.periodo, notas.materia, notas.nota
                    FROM notas
                    INNER JOIN estudiantes ON notas.documento = estudiantes.documento
                """)
            except sqlite3.Error as err:
                messagebox.showerror("Error", f"No se pudo cargar las notas: {err}")
                return

        notas = self.cursor.fetchall()

        for nota in notas:
            self.tabla_notas.insert('', 'end', values=nota)

    def cargar_estudiantes(self):
        for item in self.tabla_estudiantes.get_children():
            self.tabla_estudiantes.delete(item)

        self.cursor.execute("SELECT * FROM estudiantes")
        estudiantes = self.cursor.fetchall()

        for estudiante in estudiantes:
            self.tabla_estudiantes.insert('', 'end', values=(
                estudiante[1],
                estudiante[2],
                estudiante[3],
                estudiante[4],
                estudiante[5],
                estudiante[6]
            ))

    def cargar_notas(self):
        for item in self.tabla_notas.get_children():
            self.tabla_notas.delete(item)

        self.cursor.execute("SELECT * FROM notas")
        notas = self.cursor.fetchall()

        for nota in notas:
            self.cursor.execute("SELECT * FROM estudiantes WHERE documento = ?", (nota[1],))
            estudiante = self.cursor.fetchone()
            if estudiante:
                self.tabla_notas.insert('', 'end', values=(
                    nota[1],
                    estudiante[2],
                    estudiante[3],
                    estudiante[4],
                    nota[2],
                    nota[3],
                    nota[4]
                ))

    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    login = Login()
    login.run()
