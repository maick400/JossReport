from fastapi import APIRouter, Request 
from fastapi.responses import JSONResponse, Response
# from schemas.core.UsuarioTipoSchema import UsuarioTipo
from settings import *
from fastapi.responses import FileResponse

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

import tempfile
import datetime
from fastapi.responses import StreamingResponse
from io import BytesIO


router = APIRouter(
    prefix="/core",
    tags=["core"],
 )


@router.post("/doc")
async def generate_pdf(request: Request):
    buffer = BytesIO()
    data = await request.json()
    paginas_totales = data.get("pagina", '1')
    nombre = data.get("nombre", 'Sin nombre')
    cuenta = data.get("cuenta", '0000000000')
    ci_ruc = data.get("ci_ruc", '123456789001')
    ciclo = data.get("ciclo", 'CICLO 1')
    datos = data.get("datos")
    movimientos = datos.split("\n")
    formated = [["FECHA", "OFIC.", "N.DOC.", "DESCRIPCION", "DEBITO", "CREDITO", "SALDO"]]
    sylesN = ParagraphStyle(name='custoom', fontSize=9, alignment=TA_LEFT)

    for item in movimientos:
        new_item = item.split("\t")
        formated.append([new_item[0], new_item[1], Paragraph(new_item[2],sylesN),new_item[3],new_item[4],new_item[5], new_item[6]])
    print(formated)
    

    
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



    doc = SimpleDocTemplate(buffer, pagesize=A4,    
                            topMargin=HEADER_HEIGHT,
                            bottomMargin=90  # evita que la tabla baje demasiado
                            )  # <-- margen superior después del encabezado )
    sylesN = ParagraphStyle(name='custoom', fontSize=9, alignment=TA_LEFT)

    # 2️⃣ Datos de ejemplo
    # 2️⃣ Datos reales de ejemplo
    data = formated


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
                    Spacer(1,3),
                    descripcion, 
                     
                
                PageBreak()]


    # 4️⃣ Funciones para encabezado y pie de página
    def header_footer(canvas:canvas.Canvas, doc):
        page_number = canvas.getPageNumber()
        width, height = A4

        # Encabezado
        
        canvas.saveState()
        canvas.drawImage("static/logo.png", 14.4,height - 100, width=185, height=60, mask="auto")
        canvas.setFont("Helvetica", 10)

        canvas.drawString(width - 80, height - 35, f"Página {int(page_number) + 1} de {paginas_totales + 2}")
        canvas.setFont("Helvetica", 17)
        canvas.drawString(width - 189, height - 60, "ESTADO DE CUENTA")
        canvas.setFillColor(colors.HexColor("#e5e5e5"))
        canvas.roundRect(15, height - 190, width - 29 , 63, 5, stroke= 1 , fill=True)
        canvas.setFont("Helvetica", 12)
        canvas.setFillColor(colors.HexColor("#000000"))
        canvas.drawString(27, height - 145, f"{nombre}")
        canvas.drawString(27.2, height - 145.2, f"{nombre}")
        canvas.drawString(width - 170, height - 145, "C.I./RUC:")
        canvas.drawString(width - 170.2, height - 145.2, "C.I./RUC:")
        canvas.drawString(width - 113, height - 145, f"{ci_ruc}")
        canvas.drawString(28, height - 180, f"CUENTA: {cuenta}")
        canvas.drawString(width - 173, height - 180, f"{ciclo}")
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
            canvas.drawCentredString(x=width/2, y=86,text=f"Daremos por recibida su conformidad al presente estado de cuenta, a menos que en 30 días recibamos su aviso por escrito de algún reparo")
            
        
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
    buffer.seek(0)
    return StreamingResponse(
        buffer,
        media_type="application/pdf",
        headers={
            "Content-Disposition": "attachment; filename=reporte_profesional.pdf"
        })
    # return JSONResponse(content={'status': 'ok'}, status_code=200)

