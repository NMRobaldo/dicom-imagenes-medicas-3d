"""Lectura de metadatos DICOM: tags de identificación y tags de imagen."""
import pydicom

RUTA_DICOM = "data/IMG00002.dcm"  # ajustar según dónde subas el archivo

ds = pydicom.dcmread(RUTA_DICOM)

print("=== IDENTIFICACIÓN DEL PACIENTE ===")
print(f"Nombre:              {ds.PatientName}")
print(f"ID del paciente:     {ds.PatientID}")
print(f"Fecha de nacimiento: {ds.PatientBirthDate}")
print(f"Sexo:                {ds.PatientSex}")
print(f"Fecha del estudio:   {ds.StudyDate}")

print("\n=== PARÁMETROS DE LA IMAGEN ===")
print(f"Dimensiones (filas x columnas): {ds.Rows} x {ds.Columns}")
print(f"Espaciado de píxel (mm):        {ds.PixelSpacing}")
print(f"Grosor de corte (mm):           {ds.SliceThickness}")
print(f"Modalidad:                      {ds.Modality}")
