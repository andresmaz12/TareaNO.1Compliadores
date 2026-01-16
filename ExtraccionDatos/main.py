import re
import pandas as pd 
from PyPDF2 import PdfReader

rutaAcceso = "C:\\ProyectosVS\\BusquedaPython\\Analisis Anual 2018 ETAS.pdf"
archivo = PdfReader(rutaAcceso)

datosPagina = archivo.pages[4]
print("HolaS")
print(repr(datosPagina.extract_text()))

patron = r"\n(\d+\s\d+)\s(\p{L}+\s*\p{L}+\s*(\p{L}*,*\n*\s*)*)\d*(-\s\d*)*"
datos = re.findall(patron, datosPagina)
print(datos)

etas = pd.DataFrame(datos, columns=["NO.", "SE", "Area de Salud", "ETA Reportada", "Fuentes de Codigo", "NO. de Casos"])