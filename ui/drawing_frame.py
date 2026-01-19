import customtkinter as ctk

class DrawingFrame(ctk.CTkFrame):
    def __init__(self, master, width=400, height=300):
        super().__init__(master, width=width, height=height)
        
        self.label_title = ctk.CTkLabel(self, text="Vista Previa", font=ctk.CTkFont(size=14, weight="bold"))
        self.label_title.pack(pady=5)

        self.canvas = ctk.CTkCanvas(self, width=width, height=height, bg="#2b2b2b", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True, padx=10, pady=10)

    def draw_window(self, width_mm, height_mm, type_key, sash_count):
        """
        Draws the window schematic on the canvas.
        """
        self.canvas.delete("all")
        
        c_width = self.canvas.winfo_width()
        c_height = self.canvas.winfo_height()
        
        # Avoid zero or tiny dimensions
        if c_width < 50: c_width = 300
        if c_height < 50: c_height = 200

        # Calculate Scale
        # Padding around
        padding = 40
        available_w = c_width - (padding * 2)
        available_h = c_height - (padding * 2)
        
        scale_w = available_w / width_mm
        scale_h = available_h / height_mm
        scale = min(scale_w, scale_h)
        
        draw_w = width_mm * scale
        draw_h = height_mm * scale
        
        # Center contents
        start_x = (c_width - draw_w) / 2
        start_y = (c_height - draw_h) / 2
        
        # Draw Outer Frame
        self.canvas.create_rectangle(
            start_x, start_y, 
            start_x + draw_w, start_y + draw_h, 
            outline="white", width=3
        )
        
        # Draw Sashes
        sash_width = draw_w / sash_count
        
        for i in range(sash_count):
            x1 = start_x + (i * sash_width)
            y1 = start_y
            x2 = x1 + sash_width
            y2 = start_y + draw_h
            
            # Sash Rectangle
            self.canvas.create_rectangle(
                x1, y1, x2, y2,
                outline="gray", width=2
            )
            
            # Draw Opening Indicators (Simple Arrows/Lines)
            mid_x = (x1 + x2) / 2
            mid_y = (y1 + y2) / 2
            
            if type_key == 'corredera':
                # Draw arrow -> or <-
                # Alternating arrows for visual effect
                direction = 1 if i % 2 == 0 else -1 
                arrow_len = sash_width * 0.3
                
                self.canvas.create_line(
                    mid_x - (arrow_len/2 * direction), mid_y,
                    mid_x + (arrow_len/2 * direction), mid_y,
                    fill="cyan", arrow=ctk.LAST, width=2
                )
            
            elif type_key == 'fija':
                # X or nothing? Usually nothing or diagonal lines
                pass 
                
            elif type_key == 'proyectante':
                # V shape
                self.canvas.create_line(x1, y2, mid_x, y1, fill="cyan", width=1)
                self.canvas.create_line(mid_x, y1, x2, y2, fill="cyan", width=1)

        # Label Dimensions
        self.canvas.create_text(
            start_x + draw_w / 2, start_y - 15,
            text=f"{width_mm} mm", fill="white", font=("Arial", 10)
        )
        self.canvas.create_text(
            start_x - 20, start_y + draw_h / 2,
            text=f"{height_mm} mm", fill="white", font=("Arial", 10), angle=90
        )
