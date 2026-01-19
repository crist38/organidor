import customtkinter as ctk
from ui.pricing_frame import PricingFrame
from ui.results_frame import ResultsFrame
from ui.drawing_frame import DrawingFrame
from logic.pricing import calculate_window_price
from logic.cut_list import get_cut_list

from logic.export import export_to_pdf
import customtkinter as ctk

class MainWindow(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.current_data = {} # Store last calculation inputs

        self.title("Cotizador de Ventanas Beta")
        self.geometry("1100x700")

        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=3) # More space for results/drawing
        self.grid_rowconfigure(0, weight=1)

        # Pricing Form (Left)
        self.pricing_frame = PricingFrame(self, calculate_callback=self.calculate)
        self.pricing_frame.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")

        # Right Side Container (Drawing + Results)
        self.right_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.right_frame.grid(row=0, column=1, padx=10, pady=10, sticky="nsew")
        self.right_frame.grid_rowconfigure(0, weight=2) # Drawing takes more space
        self.right_frame.grid_rowconfigure(1, weight=1) # Results below
        self.right_frame.grid_columnconfigure(0, weight=1)

        # Drawing Frame (Top Right)
        self.drawing_frame = DrawingFrame(self.right_frame)
        self.drawing_frame.grid(row=0, column=0, padx=5, pady=5, sticky="nsew")

        # Results Display (Bottom Right)
        self.results_frame = ResultsFrame(self.right_frame)
        self.results_frame.grid(row=1, column=0, padx=5, pady=5, sticky="nsew")
        # Link Export Action
        self.results_frame.set_export_callback(self.export_pdf)

    def export_pdf(self):
        if not self.results_frame.current_price:
             print("Nothing to export")
             return
             
        filename = ctk.filedialog.asksaveasfilename(defaultextension=".pdf", filetypes=[("PDF Files", "*.pdf")])
        if filename:
            try:
                export_to_pdf(
                    filename, 
                    self.current_data,
                    self.results_frame.current_price,
                    self.results_frame.current_pauta
                )
                print("Export success")
            except Exception as e:
                print(f"Export Error: {e}")

    def calculate(self, data):
        print(f"Calculating for: {data}")
        self.current_data = data
        
        # 0. Draw Visuals
        try:
            self.drawing_frame.draw_window(
                width_mm=data['width'],
                height_mm=data['height'],
                type_key=data['type_key'],
                sash_count=data['sash_count']
            )
        except Exception as e:
            print(f"Error drawing window: {e}")

        # 1. Calc Price
        try:
            price = calculate_window_price(**data)
            self.results_frame.update_price(price)
        except Exception as e:
            print(f"Error calculating price: {e}")
            self.results_frame.update_price(0)

        # 2. Calc Cut List
        pauta = get_cut_list(
            line=data['line'], 
            type_key=data['type_key'], 
            width=data['width'], 
            height=data['height']
        )
        
        self.results_frame.update_cut_list(pauta)
        if not pauta:
            print("Cut list logic not implemented for this configuration yet.")

if __name__ == "__main__":
    app = MainWindow()
    app.mainloop()
