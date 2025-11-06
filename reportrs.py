# from reportlab.pdfgen import canvas

# c = canvas.Canvas ("reporte.pdf")
# c.drawString(100, 500, "Documento que generar")
# c.save()
# from reportlab.pdfgen import canvas
# from reportlab.lib.pagesizes import A4
# from reportlab.lib import colors

# c = canvas.Canvas("reporte.pdf", A4)

# width, height = A4 

# c.setFont ("Helvetica", 12 )
# c.drawString (x= 100 , y=height -  100, text=" Set texto font ", )

# # Texto en negrita
# c.setFont("Helvetica-Bold", 14)
# c.drawString(100, height - 120, "Texto en negrita")


# c.setFillColor(colors.blueviolet)
# c.drawString (100, 300 , "Texto blueviolet")

# c.rect(50, 500 , 200, 10,fill=True)

# c.circle (200, 400, 50)

# c.setStrokeColor(colors.black)
# c.line(50,50,200, 50)
# c.save()
# from reportlab.lib.pagesizes import A4
# from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
# from reportlab.lib import colors
# from reportlab.lib.styles import getSampleStyleSheet

# doc = SimpleDocTemplate("reporte_completo.pdf", pagesize=A4)
# styles = getSampleStyleSheet()

# titulo = Paragraph("Reporte de Estudiantes", styles["Title"])
# parrafo = Paragraph("A continuación se muestra la lista de estudiantes registrados.", styles["Normal"])

# data = [
#     ["ID", "Nombre", "Nota"],
#     [1, "Erick Chun", 9.5],
#     [2, "María Pérez", 8.7],
#     [3, "Carlos Vega", 9.0]
# ]

# tabla = Table(data, colWidths=[50, 200, 80])
# tabla.setStyle(TableStyle([
#     ("BACKGROUND", (0,0), (-1,0), colors.grey),
#     ("TEXTCOLOR", (0,0), (-1,0), colors.whitesmoke),
#     ("ALIGN", (0,0), (-1,-1), "CENTER"),
#     ("GRID", (0,0), (-1,-1), 0.5, colors.black),
#     ("BACKGROUND", (0,1), (-1,-1), colors.beige)
# ]))

# elementos = [titulo, Spacer(1, 20), parrafo, Spacer(1, 20), tabla]
# doc.build(elementos)
# print("✅ PDF completo generado.")

from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from datetime import datetime
from reportlab.pdfgen import canvas
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.platypus import Flowable
from reportlab.platypus import Flowable
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4

class LineasInferioresFlowable(Flowable):
    def __init__(self):
        super().__init__()
        self.height = 10 # espacio vertical que ocupa (ajustable)
    
    def draw(self):
        canvas = self.canv
        width, height = A4

        # --- Líneas de tabla inferiores ---
        canvas.setStrokeColor(colors.black)
        canvas.setLineWidth(0.5)
        canvas.setFillColor(colors.white)
        canvas.roundRect(-63.5, 3, width - 29.1, 9, 5, stroke=True )
        canvas.rect(-63.5, 7.5,566, height=5, fill=True, stroke=False)


        canvas.line(-63.5, 7 , -63.5, 13)
        canvas.line(-17, 3 , -17, 13)
        canvas.line(29.5, 3 , 29.5, 13)
        canvas.line(75.7, 3 , 75.7, 13)
        canvas.line(307.8, 3 , 307.8, 13)
        canvas.line(372.8, 3 , 372.8, 13)
        canvas.line(437.8, 3 , 437.8, 13)
        # canvas.line(153.75, 100 , 153.75, 110)
        canvas.line(502.8, 7.5 , 502.8, 13)
        # canvas.line(385.7, 100 , 385.7, 110)
        # canvas.line(450.75, 100 , 450.75, 110)
        # canvas.line(515.7, 100 , 515.7 , 110)
        # canvas.line(580.7, 105 , 580.7 , 110)
        # canvas.line(14.5, 105 , 14.5, 110)

        # --- Texto inferior ---
        canvas.setFillColor(colors.black)
        canvas.setFont("Helvetica", 7)
       
        page_number = canvas.getPageNumber()
        # canvas.drawCentredString(
        #     x=width / 2,
        #     y=86,
        #     text=f"Daremos por recibida su conformidad al presente estado de cuenta, "
        #          f"a menos que en 30 días recibamos su aviso por escrito de algún reparo {page_number}"
        # )

HEADER_HEIGHT = 212 # ajusta si cambias el encabezado


# 1️⃣ Estilos y documento
styles = getSampleStyleSheet()


sylesN = ParagraphStyle(name='custoom', fontSize=9, alignment=TA_LEFT)

doc = SimpleDocTemplate("reporte_profesional.pdf", pagesize=A4,    
                        topMargin=HEADER_HEIGHT,
                        bottomMargin=90  # evita que la tabla baje demasiado
                        )  # <-- margen superior después del encabezado )

# 2️⃣ Datos de ejemplo
# 2️⃣ Datos reales de ejemplo
data = [
    ["FECHA", "OFIC.", "N.DOC.", "DESCRIPCION", "DEBITO", "CREDITO", "SALDO"],
    ["08-sep", "12", Paragraph("93878180", sylesN), "TRANSFERENCIA INTERBANCARIA ENVIADA", "50.72", "0.00", "4949.44"],
    ["08-sep", "12", Paragraph("103592462", sylesN), "TRANSFERENCIA INTERNET", "0.00", "310.00", "5259.44"],
    ["08-sep", "12", Paragraph("103660003", sylesN), "PAGO MOVIST TRF 00000000000963104119", "80.00", "0.00", "5179.44"],
    ["09-sep", "12", Paragraph("42919445", sylesN), "TRANSFERENCIA INTERNET", "0.00", "230.00", "5409.44"],
    ["09-sep", "12", Paragraph("43010539", sylesN), "**COMISION TRANSFERENCIA INTERBANCARIA EN", "0.36", "0.00", "5409.08"],
    ["09-sep", "12", Paragraph("43010539", sylesN), "IVA COBRADO", "0.05", "0.00", "5409.03"],
    ["09-sep", "12", Paragraph("43010539", sylesN), "TRANSFERENCIA INTERBANCARIA ENVIADA", "30.00", "0.00", "5379.03"],
    ["10-sep", "12", Paragraph("6951407", sylesN), "TRANSFERENCIA INTERNET", "0.00", "140.00", "5519.03"],
    ["10-sep", "12", Paragraph("6977034", sylesN), "**COMISION TRANSFERENCIA INTERBANCARIA EN", "0.36", "0.00", "5518.67"],
    ["10-sep", "12", Paragraph("6977034", sylesN), "IVA COBRADO", "0.05", "0.00", "5518.62"],
    ["10-sep", "12", Paragraph("6977034", sylesN), "TRANSFERENCIA INTERBANCARIA ENVIADA", "140.00", "0.00", "5378.62"],
    ["12-sep", "12", Paragraph("18116934", sylesN), "TRANSFERENCIA INTERNET", "0.00", "200.00", "5578.62"],
    ["08-sep", "12", Paragraph("93878180", sylesN), "TRANSFERENCIA INTERBANCARIA ENVIADA", "50.72", "0.00", "4949.44"],
    ["08-sep", "12", Paragraph("103592462", sylesN), "TRANSFERENCIA INTERNET", "0.00", "310.00", "5259.44"],
    ["08-sep", "12", Paragraph("103660003", sylesN), "PAGO MOVIST TRF 00000000000963104119", "80.00", "0.00", "5179.44"],
    ["09-sep", "12", Paragraph("42919445", sylesN), "TRANSFERENCIA INTERNET", "0.00", "230.00", "5409.44"],
    ["09-sep", "12", Paragraph("43010539", sylesN), "**COMISION TRANSFERENCIA INTERBANCARIA EN", "0.36", "0.00", "5409.08"],
    ["09-sep", "12", Paragraph("43010539", sylesN), "IVA COBRADO", "0.05", "0.00", "5409.03"],
    ["16-sep", "12", Paragraph("90058826", sylesN), "TRANSFERENCIA INTERNET", "75.00", "0.00", "6001.13"],
    ["18-sep", "12", Paragraph("62984375", sylesN), "TRANSFERENCIA INTERNET", "40.80", "0.00", "5960.33"],
    ["22-sep", "12", Paragraph("13874053", sylesN), "TRANSFERENCIA INTERNET", "20.87", "0.00", "5939.46"],
    ["22-sep", "12", Paragraph("18251544", sylesN), "TRANSFERENCIA INTERNET", "20.15", "0.00", "5919.31"],
    ["22-sep", "12", Paragraph("67521646", sylesN), "TRANSFERENCIA INTERNET", "30.10", "0.00", "5889.21"],
    ["22-sep", "12", Paragraph("81523747", sylesN), "TRANSFERENCIA INTERNET", "0.00", "200.00", "6089.21"],
    ["22-sep", "12", Paragraph("82001227", sylesN), "TRANSFERENCIA INTERNET", "10.00", "0.00", "6079.21"],
    ["09-sep", "12", Paragraph("43010539", sylesN), "IVA COBRADO", "0.05", "0.00", "5409.03"],
    ["09-sep", "12", Paragraph("43010539", sylesN), "TRANSFERENCIA INTERBANCARIA ENVIADA", "30.00", "0.00", "5379.03"],
    ["10-sep", "12", Paragraph("6951407", sylesN), "TRANSFERENCIA INTERNET", "0.00", "140.00", "5519.03"],
    ["10-sep", "12", Paragraph("6977034", sylesN), "**COMISION TRANSFERENCIA INTERBANCARIA EN", "0.36", "0.00", "5518.67"],
    ["10-sep", "12", Paragraph("6977034", sylesN), "IVA COBRADO", "0.05", "0.00", "5518.62"],
    ["10-sep", "12", Paragraph("6977034", sylesN), "TRANSFERENCIA INTERBANCARIA ENVIADA", "140.00", "0.00", "5378.62"],
    ["12-sep", "12", Paragraph("18116934", sylesN), "TRANSFERENCIA INTERNET", "0.00", "200.00", "5578.62"],
    ["12-sep", "402", Paragraph("18330111", sylesN), "RETIRO ATM BP ISLA S.M MARIANAS GY", "20.00", "0.00", "5558.62"],
    ["12-sep", "12", Paragraph("25669530", sylesN), "TRANSFERENCIA INTERNET", "0.00", "200.00", "5758.62"],
    ["12-sep", "12", Paragraph("25752761", sylesN), "TRANSFERENCIA INTERBANCARIA ENVIADA", "70.74", "0.00", "5687.88"],
    ["15-sep", "12", Paragraph("71051483", sylesN), "TRANSFERENCIA INTERNET", "30.00", "0.00", "5657.88"],
    ["15-sep", "12", Paragraph("75292322", sylesN), "TRANSFERENCIA INTERNET", "0.00", "200.00", "5857.88"],
    ["22-sep", "12", Paragraph("82001227", sylesN), "TRANSFERENCIA INTERNET", "10.00", "0.00", "6079.21"],
    ["09-sep", "12", Paragraph("43010539", sylesN), "IVA COBRADO", "0.05", "0.00", "5409.03"],
    ["09-sep", "12", Paragraph("43010539", sylesN), "TRANSFERENCIA INTERBANCARIA ENVIADA", "30.00", "0.00", "5379.03"],
    ["10-sep", "12", Paragraph("6951407", sylesN), "TRANSFERENCIA INTERNET", "0.00", "140.00", "5519.03"],
    ["10-sep", "12", Paragraph("6977034", sylesN), "**COMISION TRANSFERENCIA INTERBANCARIA EN", "0.36", "0.00", "5518.67"],
    ["10-sep", "12", Paragraph("6977034", sylesN), "IVA COBRADO", "0.05", "0.00", "5518.62"],
    ["10-sep", "12", Paragraph("6977034", sylesN), "TRANSFERENCIA INTERBANCARIA ENVIADA", "140.00", "0.00", "5378.62"],
    ["12-sep", "12", Paragraph("18116934", sylesN), "TRANSFERENCIA INTERNET", "0.00", "200.00", "5578.62"],
    ["12-sep", "402", Paragraph("18330111", sylesN), "RETIRO ATM BP ISLA S.M MARIANAS GY", "20.00", "0.00", "5558.62"],
    ["12-sep", "12", Paragraph("25669530", sylesN), "TRANSFERENCIA INTERNET", "0.00", "200.00", "5758.62"],
    ["12-sep", "12", Paragraph("25752761", sylesN), "TRANSFERENCIA INTERBANCARIA ENVIADA", "70.74", "0.00", "5687.88"],
    ["15-sep", "12", Paragraph("71051483", sylesN), "TRANSFERENCIA INTERNET", "30.00", "0.00", "5657.88"],
    ["15-sep", "12", Paragraph("75292322", sylesN), "TRANSFERENCIA INTERNET", "0.00", "200.00", "5857.88"],
    ["15-sep", "12", Paragraph("75734986", sylesN), "TRANSFERENCIA INTERNET", "50.00", "0.00", "5807.88"],
    ["15-sep", "12", Paragraph("80757656", sylesN), "TRANSFERENCIA INTERNET", "0.00", "220.00", "6027.88"],
    ["15-sep", "12", Paragraph("83355808", sylesN), "TRANSFERENCIA INTERNET", "50.80", "0.00", "5977.08"],
    ["15-sep", "12", Paragraph("88225969", sylesN), "TRANSFERENCIA INTERNET", "50.00", "0.00", "5927.08"],
    ["15-sep", "12", Paragraph("91779821", sylesN), "TRANSFERENCIA INTERNET", "20.00", "0.00", "5907.08"],
    ["15-sep", "12", Paragraph("98094775", sylesN), "TRANSFERENCIA INTERNET", "50.00", "0.00", "5857.08"],
    ["15-sep", "12", Paragraph("11162090", sylesN), "TRANSFERENCIA INTERNET", "60.95", "0.00", "5796.13"],
    ["15-sep", "12", Paragraph("20740227", sylesN), "TRANSFERENCIA INTERNET", "0.00", "280.00", "6076.13"],
    ["16-sep", "12", Paragraph("90058826", sylesN), "TRANSFERENCIA INTERNET", "75.00", "0.00", "6001.13"],
    ["18-sep", "12", Paragraph("62984375", sylesN), "TRANSFERENCIA INTERNET", "40.80", "0.00", "5960.33"],
    ["22-sep", "12", Paragraph("13874053", sylesN), "TRANSFERENCIA INTERNET", "20.87", "0.00", "5939.46"],
    ["22-sep", "12", Paragraph("18251544", sylesN), "TRANSFERENCIA INTERNET", "20.15", "0.00", "5919.31"],
    ["15-sep", "12", Paragraph("75292322", sylesN), "TRANSFERENCIA INTERNET", "0.00", "200.00", "5857.88"],
    ["15-sep", "12", Paragraph("75734986", sylesN), "TRANSFERENCIA INTERNET", "50.00", "0.00", "5807.88"],
    ["15-sep", "12", Paragraph("80757656", sylesN), "TRANSFERENCIA INTERNET", "0.00", "220.00", "6027.88"],
    ["15-sep", "12", Paragraph("83355808", sylesN), "TRANSFERENCIA INTERNET", "50.80", "0.00", "5977.08"],
    ["15-sep", "12", Paragraph("88225969", sylesN), "TRANSFERENCIA INTERNET", "50.00", "0.00", "5927.08"],
    ["15-sep", "12", Paragraph("91779821", sylesN), "TRANSFERENCIA INTERNET", "20.00", "0.00", "5907.08"],
    ["15-sep", "12", Paragraph("98094775", sylesN), "TRANSFERENCIA INTERNET", "50.00", "0.00", "5857.08"],
    ["15-sep", "12", Paragraph("11162090", sylesN), "TRANSFERENCIA INTERNET", "60.95", "0.00", "5796.13"],
    ["15-sep", "12", Paragraph("20740227", sylesN), "TRANSFERENCIA INTERNET", "0.00", "280.00", "6076.13"],
    ["16-sep", "12", Paragraph("90058826", sylesN), "TRANSFERENCIA INTERNET", "75.00", "0.00", "6001.13"],
    ["18-sep", "12", Paragraph("62984375", sylesN), "TRANSFERENCIA INTERNET", "40.80", "0.00", "5960.33"],
    ["22-sep", "12", Paragraph("13874053", sylesN), "TRANSFERENCIA INTERNET", "20.87", "0.00", "5939.46"],
    ["22-sep", "12", Paragraph("18251544", sylesN), "TRANSFERENCIA INTERNET", "20.15", "0.00", "5919.31"],
    ["15-sep", "12", Paragraph("75292322", sylesN), "TRANSFERENCIA INTERNET", "0.00", "200.00", "5857.88"],
    ["15-sep", "12", Paragraph("75734986", sylesN), "TRANSFERENCIA INTERNET", "50.00", "0.00", "5807.88"],
    ["15-sep", "12", Paragraph("80757656", sylesN), "TRANSFERENCIA INTERNET", "0.00", "220.00", "6027.88"],
    ["15-sep", "12", Paragraph("83355808", sylesN), "TRANSFERENCIA INTERNET", "50.80", "0.00", "5977.08"],
    ["15-sep", "12", Paragraph("88225969", sylesN), "TRANSFERENCIA INTERNET", "50.00", "0.00", "5927.08"],
    ["15-sep", "12", Paragraph("91779821", sylesN), "TRANSFERENCIA INTERNET", "20.00", "0.00", "5907.08"],
    ["15-sep", "12", Paragraph("98094775", sylesN), "TRANSFERENCIA INTERNET", "50.00", "0.00", "5857.08"],
    ["15-sep", "12", Paragraph("11162090", sylesN), "TRANSFERENCIA INTERNET", "60.95", "0.00", "5796.13"],
    ["15-sep", "12", Paragraph("20740227", sylesN), "TRANSFERENCIA INTERNET", "0.00", "280.00", "6076.13"],
    ["16-sep", "12", Paragraph("90058826", sylesN), "TRANSFERENCIA INTERNET", "75.00", "0.00", "6001.13"],
    ["18-sep", "12", Paragraph("62984375", sylesN), "TRANSFERENCIA INTERNET", "40.80", "0.00", "5960.33"],
    ["22-sep", "12", Paragraph("13874053", sylesN), "TRANSFERENCIA INTERNET", "20.87", "0.00", "5939.46"],
    ["22-sep", "12", Paragraph("18251544", sylesN), "TRANSFERENCIA INTERNET", "20.15", "0.00", "5919.31"],
    ["22-sep", "12", Paragraph("67521646", sylesN), "TRANSFERENCIA INTERNET", "30.10", "0.00", "5889.21"],
    ["22-sep", "12", Paragraph("81523747", sylesN), "TRANSFERENCIA INTERNET", "0.00", "200.00", "6089.21"],
    ["22-sep", "12", Paragraph("82001227", sylesN), "TRANSFERENCIA INTERNET", "10.00", "0.00", "6079.21"],
    ["22-sep", "206", Paragraph("14514976", sylesN), "REMESA CHEQUES", "0.00", "192.00", "6271.21"],
    ["23-sep", "12", Paragraph("54702463", sylesN), "TRANSFERENCIA INTERNET", "20.00", "0.00", "6251.21"]
]


tabla = Table(data, colWidths=[46.5, 46.5, 46.2, 232, 65,65,65], repeatRows=1)
tabla.setStyle(TableStyle([
    ("BACKGROUND", (0,0), (-1,0), colors.transparent),
    ("FONT", (0,0), (-1,0), "Helvetica"),
    ("FONTSIZE", (0,0), (-1,0), 9),
    ("FONTSIZE", (0,1), (-1,-1), 9),
    ("TEXTCOLOR", (0,0), (-1,0), colors.black),
    ("ALIGN", (0,0), (-1,-1), "CENTER"),
    ("ALIGN", (1,1), (3,-1), "LEFT"),
    ("ALIGN", (4,1), (5,-1), "RIGHT"),
    ("VALIGN", (0, 1), (-1, -1), "TOP"),

    # ("GRID", (0,0), (-1,-1), 0.5, colors.black),
    ('LINEBEFORE', (0, 0), (-1, -1), 0.5, colors.black),  # líneas internas
    ('LINEAFTER', (-1, 0), (-1, -1), 0.5, colors.black), 
    ("TOPPADDING", (0,0), (-1,-1), 0.5),
    ("BOTTOMPADDING", (0,0), (-1,-1), 0.5),
    # ("BACKGROUND", (0,1), (-1,-1), colors.whitesmoke),
    ("LEFTPADDING", (2,1), (2,-1), 2),
    ("RIGHTPADDING", (2,1), (2,-1), 2),
]))


# 3️⃣ Elementos principales
# titulo = Paragraph("Reporte de Empleados", styles["Title"])
description_styles = ParagraphStyle(name="Stilos", fontName="Helvetica", fontSize=7,alignment=1)
descripcion = Paragraph("Daremos por recibida su conformidad al presente estado de cuenta, a menos que en 30 días recibamos su aviso por escrito de algún reparo", description_styles)
# espacio = Spacer(1, 20)
espacio = Spacer(1,140)
elementos = [ tabla,
             
                 LineasInferioresFlowable(),  # <--- se dibuja justo después de la tabla

                descripcion,  
             
             PageBreak()]

paginas_totales = 3

# 4️⃣ Funciones para encabezado y pie de página
def header_footer(canvas:canvas.Canvas, doc):
    page_number = canvas.getPageNumber()
    width, height = A4

    # Encabezado
    
    canvas.saveState()
    canvas.drawImage("static/logo.png", 12,height - 100, width=185, height=60, mask="auto")
    canvas.setFont("Helvetica", 10)

    canvas.drawString(width - 80, height - 35, "Página 1 de 4")
    canvas.setFont("Helvetica", 17)
    canvas.drawString(width - 189, height - 60, "ESTADO DE CUENTA")
    canvas.setFillColor(colors.HexColor("#e5e5e5"))
    canvas.roundRect(15, height - 190, width - 29 , 63, 5, stroke= 1 , fill=True)
    canvas.setFont("Helvetica", 12)
    canvas.setFillColor(colors.HexColor("#000000"))
    canvas.drawString(27, height - 145, "DIAZ PENA WILSON ALEXANDER")
    canvas.drawString(27.1, height - 145, "DIAZ PENA WILSON ALEXANDER")
    canvas.drawString(width - 170, height - 145, "C.I./RUC:")
    canvas.drawString(width - 170.1, height - 145, "C.I./RUC:")
    canvas.drawString(width - 113, height - 145, "0750317422")
    canvas.drawString(28, height - 180, "CUENTA: 2211302758")
    canvas.drawString(width - 173, height - 180, "CICLO 1")
    canvas.setFillColor(colors.HexColor("#e5e5e5"))
    canvas.setLineWidth(0.5)
    canvas.roundRect(14.6, height - 218, width - 29.1, 25, 5, stroke=True , fill=True)
    
    canvas.rect(15, height - 218, width - 29 ,10,fill=True, stroke= False)
    canvas.setFont("Helvetica", 11)
    canvas.setFont("Helvetica", 11)
    canvas.setFillColor(colors.HexColor("#000000"))
    canvas.drawString(width - (width/2) - 74, height - 212, "DETALLE DE MOVIMIENTOS")
    # encabezado tabla
    canvas.setFont("Helvetica", 9)
    canvas.setFillColor(colors.black)
    canvas.drawString(22.6, height -  227.5, "FECHA")
    canvas.drawString(72.3, height -  227.5, "OFIC.")
    canvas.drawString(115, height -   227.5, "N.DOC.")
    canvas.drawString(238.3, height - 227.5, "DESCRIPCION")
    canvas.drawString(401.5, height - 227.5, "DEBITO")
    canvas.drawString(463.2, height - 227.5, "CREDITO")
    canvas.drawString(533.1, height - 227.5, "SALDO")
    # bordes encabbezado 
    canvas.rect(15, height-218,565.5, height=0.1, fill=True)
    canvas.line(14.6, height-218 , 14.6, height-205)
    canvas.line(width - 14.5,height-218 , width - 14.5, height-205)

    
    
    # canvas.setFillColor(colors.HexColor("#003366"))
    # canvas.rect(0, height - 60, width, 60, fill=True, stroke=False)
    # canvas.setFillColor(colors.white)
    # canvas.setFont("Helvetica-Bold", 16)
    # canvas.drawString(40, height - 40, "Mi Empresa S.A.")
    # canvas.setFont("Helvetica", 10)
    # canvas.drawString(40, height - 55, "Reporte de Personal | Área de Tecnología")

    # Pie de página
    canvas.setFont("Helvetica", 9)
    canvas.setFillColor(colors.grey)
    # canvas.drawString(40, 100, f"Generado el {datetime.now().strftime('%d/%m/%Y %H:%M')}")

    if paginas_totales != page_number:    
        canvas.setFillColor(colors.white)
        canvas.roundRect(14.4, 100, width - 29.1, 9, 5, stroke=True )
        canvas.rect(14.4, 105,566, height=5, fill=True, stroke=False)
#    lineas de tabla inferiores  
        canvas.line(107.5, 100 , 107.5, 110)
        canvas.line(61, 100 , 61, 110)
        canvas.line(153.75, 100 , 153.75, 110)
        canvas.line(385.7, 100 , 385.7, 110)
        canvas.line(450.75, 100 , 450.75, 110)
        canvas.line(515.7, 100 , 515.7 , 110)
        canvas.line(580.7, 105 , 580.7 , 110)
        canvas.line(14.5, 105 , 14.5, 110)
        canvas.setFillColor(colors.black)
        canvas.setFont("Helvetica", 7)
        canvas.drawCentredString(x=width/2, y=86,text=f"Daremos por recibida su conformidad al presente estado de cuenta, a menos que en 30 días recibamos su aviso por escrito de algún reparo {page_number}")
        
    
    # banner
    canvas.setFillColor(colors.HexColor("#fddd18"))
    canvas.drawImage("static/banner.png", 14.4,7, width=566, height=29, mask="auto")
    # canvas.rect(14.4, 7,566, height=29, fill=True, stroke=False)
    canvas.restoreState()

# 5️⃣ Construcción del PDF con encabezado y pie
doc.build(
    elementos,
    onFirstPage=header_footer,
    onLaterPages=header_footer
)

print("✅ PDF profesional generado con encabezado y pie de página.")
