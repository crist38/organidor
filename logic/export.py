from fpdf import FPDF
from datetime import datetime

class PDF(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 15)
        self.cell(0, 10, 'Cotización de Ventanas', 0, 1, 'C')
        self.ln(10)

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, f'Generado el {datetime.now().strftime("%d/%m/%Y %H:%M")}', 0, 0, 'C')

def export_to_pdf(filename, data, price, pauta):
    pdf = PDF()
    pdf.add_page()
    
    # 1. Window Details
    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 10, 'Detalles de la Ventana:', 0, 1)
    
    pdf.set_font('Arial', '', 11)
    # Safe access to keys
    w = data.get('width', 0)
    h = data.get('height', 0)
    t = data.get('type_key', 'Unknown')
    l = data.get('line', 'Unknown')
    c = data.get('material_color', 'Unknown')
    g = data.get('glass_type', 'Unknown')
    
    pdf.cell(0, 7, f"Dimensiones: {w}mm x {h}mm", 0, 1)
    pdf.cell(0, 7, f"Tipo: {t}", 0, 1)
    pdf.cell(0, 7, f"Línea: {l}", 0, 1)
    pdf.cell(0, 7, f"Color: {c} | Vidrio: {g}", 0, 1)
    pdf.ln(5)
    
    # 2. Price
    formatted_price = f"${price:,.0f}".replace(",", ".")
    pdf.set_font('Arial', 'B', 14)
    pdf.cell(0, 10, f"Precio Total: {formatted_price}", 0, 1)
    pdf.ln(5)
    
    # 3. Cut List
    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 10, 'Pauta de Corte (Perfiles):', 0, 1)
    
    pdf.set_font('Arial', '', 10)
    # Header
    pdf.set_fill_color(220, 220, 220)
    pdf.cell(20, 7, 'Cant.', 1, 0, 'C', 1)
    pdf.cell(80, 7, 'Nombre', 1, 0, 'L', 1)
    pdf.cell(30, 7, 'Largo', 1, 0, 'C', 1)
    pdf.cell(30, 7, 'Corte', 1, 1, 'C', 1)
    
    for p in pauta.get('perfiles', []):
        pdf.cell(20, 7, str(p.get('cantidad',0)), 1, 0, 'C')
        pdf.cell(80, 7, str(p.get('nombre','')), 1, 0, 'L')
        pdf.cell(30, 7, f"{p.get('largo',0)}mm", 1, 0, 'C')
        pdf.cell(30, 7, str(p.get('corte','-')), 1, 1, 'C')
        
    pdf.ln(5)
    
    # 4. Glass
    if 'vidrios' in pauta:
        pdf.set_font('Arial', 'B', 12)
        pdf.cell(0, 10, 'Vidrios:', 0, 1)
        pdf.set_font('Arial', '', 10)
        
        vidrios = pauta['vidrios']
        if isinstance(vidrios, dict):
            vidrios = [vidrios]
            
        for v in vidrios:
            pdf.cell(0, 7, f"- {v.get('cantidad',0)}x {v.get('ancho',0)}x{v.get('alto',0)}mm", 0, 1)
            
    # Output
    pdf.output(filename)
    print(f"PDF saved to {filename}")
