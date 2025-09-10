import tkinter as tk
from tkinter import ttk, scrolledtext

# Datos de ejemplos de Selenium
selectores = {
    "ID": {
        "syntax": "driver.find_element(By.ID, 'username')",
        "html": '<input type="text" id="username" placeholder="Usuario">',
        "code": """from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://ejemplo.com/login")

campo_usuario = driver.find_element(By.ID, "username")
campo_usuario.send_keys("mi_usuario")""",
        "pros": "- ✅ Rápido, único, confiable\n- ❌ Solo sirve si el ID es único y estable",
        "priority": "Alta"
    },
    "Name": {
        "syntax": "driver.find_element(By.NAME, 'password')",
        "html": '<input type="password" name="password">',
        "code": """campo_password = driver.find_element(By.NAME, "password")
campo_password.send_keys("mi_contraseña")""",
        "pros": "- ✅ Útil cuando no hay ID\n- ❌ Puede repetirse en varios inputs",
        "priority": "Media"
    },
    "Class": {
        "syntax": "driver.find_element(By.CLASS_NAME, 'btn-login')",
        "html": '<button class="btn-login">Entrar</button>',
        "code": """boton = driver.find_element(By.CLASS_NAME, "btn-login")
boton.click()""",
        "pros": "- ✅ Bueno para botones y estilos comunes\n- ❌ Clases suelen repetirse mucho",
        "priority": "Media"
    },
    "XPath (Relative)": {
        "syntax": "driver.find_element(By.XPATH, \"//button[text()='Entrar']\")",
        "html": '<button>Entrar</button>',
        "code": """boton = driver.find_element(By.XPATH, "//button[text()='Entrar']")
boton.click()""",
        "pros": "- ✅ Súper flexible, selecciona casi todo\n- ❌ Verboso, frágil si cambia el HTML",
        "priority": "Alta"
    },
    "CSS Selector": {
        "syntax": "driver.find_element(By.CSS_SELECTOR, 'form#login input[type=password]')",
        "html": '<form id="login"><input type="password"></form>',
        "code": """password = driver.find_element(By.CSS_SELECTOR, "form#login input[type=password]")
password.send_keys("mi_contraseña")""",
        "pros": "- ✅ Potente y más corto que XPath\n- ❌ No soporta búsqueda por texto",
        "priority": "Alta"
    }
}

# Función para mostrar la info
def mostrar_info(selector):
    data = selectores[selector]
    syntax_text.set(data["syntax"])
    html_box.delete(1.0, tk.END)
    html_box.insert(tk.END, data["html"])
    code_box.delete(1.0, tk.END)
    code_box.insert(tk.END, data["code"])
    pros_box.delete(1.0, tk.END)
    pros_box.insert(tk.END, data["pros"])
    priority_text.set(data["priority"])

# GUI
root = tk.Tk()
root.title("Campo de Entrenamiento Selenium")
root.geometry("900x700")

# Menú de selectores
selector_label = tk.Label(root, text="Selecciona un tipo de selector:", font=("Arial", 14, "bold"))
selector_label.pack(pady=10)

selector_menu = ttk.Combobox(root, values=list(selectores.keys()), font=("Arial", 12))
selector_menu.pack()
selector_menu.bind("<<ComboboxSelected>>", lambda e: mostrar_info(selector_menu.get()))

# Sintaxis
tk.Label(root, text="✅ Sintaxis:", font=("Arial", 12, "bold")).pack(anchor="w", padx=10, pady=5)
syntax_text = tk.StringVar()
tk.Label(root, textvariable=syntax_text, font=("Consolas", 12), fg="blue").pack(anchor="w", padx=20)

# HTML ejemplo
tk.Label(root, text="🏷️ HTML de ejemplo:", font=("Arial", 12, "bold")).pack(anchor="w", padx=10, pady=5)
html_box = scrolledtext.ScrolledText(root, height=3, font=("Consolas", 11))
html_box.pack(fill="x", padx=20)

# Código Python
tk.Label(root, text="💻 Código Python:", font=("Arial", 12, "bold")).pack(anchor="w", padx=10, pady=5)
code_box = scrolledtext.ScrolledText(root, height=10, font=("Consolas", 11))
code_box.pack(fill="both", padx=20, pady=5, expand=True)

# Pros y Contras
tk.Label(root, text="⚖️ Pros y Contras:", font=("Arial", 12, "bold")).pack(anchor="w", padx=10, pady=5)
pros_box = scrolledtext.ScrolledText(root, height=5, font=("Arial", 11))
pros_box.pack(fill="both", padx=20)

# Prioridad
tk.Label(root, text="🎯 Prioridad:", font=("Arial", 12, "bold")).pack(anchor="w", padx=10, pady=5)
priority_text = tk.StringVar()
tk.Label(root, textvariable=priority_text, font=("Arial", 12), fg="darkred").pack(anchor="w", padx=20)

root.mainloop()
