import customtkinter as ctk

class PricingFrame(ctk.CTkFrame):
    def __init__(self, master, calculate_callback=None):
        super().__init__(master)
        self.calculate_callback = calculate_callback

        # Title
        self.label_title = ctk.CTkLabel(self, text="Calculadora de Precio", font=ctk.CTkFont(size=18, weight="bold"))
        self.label_title.grid(row=0, column=0, columnspan=2, padx=10, pady=10)

        # Width
        self.label_width = ctk.CTkLabel(self, text="Ancho (mm):")
        self.label_width.grid(row=1, column=0, padx=10, pady=5, sticky="e")
        self.entry_width = ctk.CTkEntry(self, placeholder_text="1000")
        self.entry_width.grid(row=1, column=1, padx=10, pady=5, sticky="w")

        # Height
        self.label_height = ctk.CTkLabel(self, text="Alto (mm):")
        self.label_height.grid(row=2, column=0, padx=10, pady=5, sticky="e")
        self.entry_height = ctk.CTkEntry(self, placeholder_text="1000")
        self.entry_height.grid(row=2, column=1, padx=10, pady=5, sticky="w")

        # Type (Corredera / Fija) - Simplified for now
        self.label_type = ctk.CTkLabel(self, text="Tipo:")
        self.label_type.grid(row=3, column=0, padx=10, pady=5, sticky="e")
        self.option_type = ctk.CTkOptionMenu(self, values=["corredera", "fija"])
        self.option_type.grid(row=3, column=1, padx=10, pady=5, sticky="w")

        # Sash Count
        self.label_sash = ctk.CTkLabel(self, text="Hojas:")
        self.label_sash.grid(row=4, column=0, padx=10, pady=5, sticky="e")
        self.option_sash = ctk.CTkOptionMenu(self, values=["1", "2", "3", "4"])
        self.option_sash.set("2")
        self.option_sash.grid(row=4, column=1, padx=10, pady=5, sticky="w")

        # Line
        self.label_line = ctk.CTkLabel(self, text="Línea:")
        self.label_line.grid(row=5, column=0, padx=10, pady=5, sticky="e")
        self.option_line = ctk.CTkOptionMenu(self, values=["al_25", "al_20", "al_5000", "al_32"]) # Add more as needed
        self.option_line.grid(row=5, column=1, padx=10, pady=5, sticky="w")

        # Color
        self.label_color = ctk.CTkLabel(self, text="Color:")
        self.label_color.grid(row=6, column=0, padx=10, pady=5, sticky="e")
        self.option_color = ctk.CTkOptionMenu(self, values=["mate", "titanio", "blanco", "negro", "madera"])
        self.option_color.grid(row=6, column=1, padx=10, pady=5, sticky="w")

        # Glass
        self.label_glass = ctk.CTkLabel(self, text="Vidrio:")
        self.label_glass.grid(row=7, column=0, padx=10, pady=5, sticky="e")
        self.option_glass = ctk.CTkOptionMenu(self, values=["inc.4", "inc.5", "inc.6", "lam.33.1", "bronce.4", "semilla.4", "catedral.4"])
        self.option_glass.grid(row=7, column=1, padx=10, pady=5, sticky="w")

        # Calculate Button
        self.btn_calculate = ctk.CTkButton(self, text="Calcular", command=self.on_calculate)
        self.btn_calculate.grid(row=8, column=0, columnspan=2, padx=10, pady=20)

    def on_calculate(self):
        try:
            width = int(self.entry_width.get())
            height = int(self.entry_height.get())
        except ValueError:
            print("Error: Invalid dimensions") # TODO: Show error dialog
            return

        data = {
            "width": width,
            "height": height,
            "type_key": self.option_type.get(),
            "sash_count": int(self.option_sash.get()),
            "line": self.option_line.get(),
            "material_color": self.option_color.get(),
            "glass_type": self.option_glass.get(),
            "accessories": [] # Future
        }

        if self.calculate_callback:
            self.calculate_callback(data)
