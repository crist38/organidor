import customtkinter as ctk

class ResultsFrame(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master)
        
        # State for Export
        self.current_price = 0
        self.current_pauta = {}
        # We need data to be passed in, currently MainWindow only calls update_price/cut_list separately.
        # We'll fix this by adding a helper in MainWindow or updating signature.
        # For now, we will store what we get.
        
        self.label_title = ctk.CTkLabel(self, text="Resultados", font=ctk.CTkFont(size=18, weight="bold"))
        self.label_title.pack(padx=10, pady=10)

        self.label_price = ctk.CTkLabel(self, text="Precio: $0", font=ctk.CTkFont(size=24, weight="bold"), text_color="#4ade80")
        self.label_price.pack(padx=10, pady=10)

        self.label_cut_list = ctk.CTkLabel(self, text="Pauta de Corte:", font=ctk.CTkFont(size=14, weight="bold"))
        self.label_cut_list.pack(padx=10, pady=(10, 5), anchor="w")

        # 1. Pack Button first at the bottom to ensure visibility
        self.btn_export = ctk.CTkButton(self, text="Exportar PDF", command=self.on_export, fg_color="green")
        self.btn_export.pack(side="bottom", padx=10, pady=10)

        # 2. Pack Textbox to fill remaining space
        self.textbox_cut_list = ctk.CTkTextbox(self, width=400, height=250)
        self.textbox_cut_list.pack(padx=10, pady=5, fill="both", expand=True)
        
        self.export_callback = None # Set by MainWindow

    def set_export_callback(self, callback):
        self.export_callback = callback

    def update_price(self, price):
        self.current_price = price
        formatted_price = f"${price:,.0f}".replace(",", ".")
        self.label_price.configure(text=f"Precio: {formatted_price}")

    def update_cut_list(self, pauta):
        self.current_pauta = pauta
        self.textbox_cut_list.delete("1.0", "end")
        
        text = "PERFILES:\n"
        for perfil in pauta.get('perfiles', []):
            corte_info = f" [{perfil.get('corte')}]" if 'corte' in perfil else ""
            text += f"- {perfil['cantidad']}x {perfil['nombre']} ({perfil['largo']}mm){corte_info}\n"
        
        text += "\nVIDRIOS:\n"
        vidrios_data = pauta.get('vidrios', [])
        
        # DEBUG: strict check
        if isinstance(vidrios_data, dict):
            vidrios_data = [vidrios_data]
        elif not isinstance(vidrios_data, list):
            vidrios_data = [] # Safety fallback
            
        for vidrio in vidrios_data:
            # Extra safety
            if isinstance(vidrio, dict):
                 cant = vidrio.get('cantidad', 0)
                 ancho = vidrio.get('ancho', 0)
                 alto = vidrio.get('alto', 0)
                 text += f"- {cant}x {ancho}x{alto}mm\n"
        
        self.textbox_cut_list.insert("1.0", text)

    def on_export(self):
        if self.export_callback:
            self.export_callback()
