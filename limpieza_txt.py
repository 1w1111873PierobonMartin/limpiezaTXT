import tkinter as tk
from tkinter import filedialog, messagebox
import unicodedata
import string

# --- Función de limpieza ---
def limpiar_texto(texto, quitar_puntuacion=False):
    # Normaliza (quita acentos y caracteres especiales)
    texto = unicodedata.normalize("NFD", texto)
    texto = texto.encode("ascii", "ignore").decode("utf-8")

    # Si el usuario eligió, eliminamos puntuación
    if quitar_puntuacion:
        texto = ''.join(c for c in texto if c not in string.punctuation)

    # Mantener saltos de línea y tabs
    texto = ''.join(c for c in texto if c == '\n' or c == '\t' or c.isprintable())
    return texto

# --- Funciones para botones ---
def cargar_archivo():
    archivo = filedialog.askopenfilename(
        title="Seleccionar archivo TXT",
        filetypes=[("Archivos de texto", "*.txt")]
    )
    if archivo:
        with open(archivo, "r", encoding="utf-8", errors="ignore") as f:
            texto_original = f.read()
        ruta_archivo.set(archivo)
        preview.delete("1.0", tk.END)
        preview.insert(tk.END, texto_original)
        messagebox.showinfo("Archivo cargado", f"Se cargó:\n{archivo}")

def limpiar_preview():
    texto_original = preview.get("1.0", tk.END)
    if not texto_original.strip():
        messagebox.showwarning("Atención", "Primero cargá un archivo")
        return
    texto_limpio = limpiar_texto(texto_original, quitar_puntuacion=check_puntuacion.get())
    preview.delete("1.0", tk.END)
    preview.insert(tk.END, texto_limpio)

def guardar_archivo():
    texto_actual = preview.get("1.0", tk.END)
    if not texto_actual.strip():
        messagebox.showwarning("Atención", "No hay texto para guardar")
        return

    archivo_salida = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Archivos de texto", "*.txt")],
        title="Guardar archivo limpio"
    )
    if archivo_salida:
        texto_limpio = limpiar_texto(texto_actual, quitar_puntuacion=check_puntuacion.get())
        with open(archivo_salida, "w", encoding="utf-8") as f:
            f.write(texto_limpio.rstrip())  # quitamos salto de línea extra al final
        messagebox.showinfo("Éxito", f"Archivo limpio guardado en:\n{archivo_salida}")

# --- Interfaz gráfica ---
ventana = tk.Tk()
ventana.title("Limpieza de TXT")
ventana.geometry("750x550")
ventana.configure(bg="#1e1e1e")  # Fondo oscuro

# Variables
ruta_archivo = tk.StringVar()
check_puntuacion = tk.BooleanVar(value=True)  # por defecto elimina puntuación

# Estilos
estilo_boton = {
    "bg": "#2d2d2d", "fg": "white",
    "activebackground": "#444", "activeforeground": "white",
    "font": ("Segoe UI", 11),
    "relief": "flat", "width": 20, "height": 2
}
estilo_label = {"bg": "#1e1e1e", "fg": "white"}

# Widgets
titulo = tk.Label(
    ventana, text="🧹 Limpieza de Archivos TXT",
    font=("Segoe UI", 14, "bold"), **estilo_label
)
titulo.pack(pady=15)

btn_cargar = tk.Button(ventana, text="📂 Cargar TXT", command=cargar_archivo, **estilo_boton)
btn_cargar.pack(pady=5)

btn_limpiar = tk.Button(ventana, text="✨ Limpiar texto (preview)", command=limpiar_preview, **estilo_boton)
btn_limpiar.pack(pady=5)

btn_guardar = tk.Button(ventana, text="💾 Guardar limpio", command=guardar_archivo, **estilo_boton)
btn_guardar.pack(pady=5)

# Checkbox para eliminar puntuación
chk_punt = tk.Checkbutton(
    ventana, text="❌ Eliminar puntuación (.,'!? etc.)",
    variable=check_puntuacion,
    onvalue=True, offvalue=False,
    bg="#1e1e1e", fg="white", selectcolor="#2d2d2d",
    font=("Segoe UI", 10)
)
chk_punt.pack(pady=5)

label_ruta = tk.Label(ventana, textvariable=ruta_archivo, wraplength=600, font=("Segoe UI", 10), **estilo_label)
label_ruta.pack(pady=10)

# Área de preview
preview = tk.Text(ventana, wrap="none", font=("Consolas", 11), bg="#2d2d2d", fg="white", insertbackground="white")
preview.pack(expand=True, fill="both", padx=15, pady=10)

# Scrollbars
scroll_y = tk.Scrollbar(preview, orient="vertical", command=preview.yview)
scroll_y.pack(side="right", fill="y")
preview.configure(yscrollcommand=scroll_y.set)

scroll_x = tk.Scrollbar(preview, orient="horizontal", command=preview.xview)
scroll_x.pack(side="bottom", fill="x")
preview.configure(xscrollcommand=scroll_x.set)

ventana.mainloop()
