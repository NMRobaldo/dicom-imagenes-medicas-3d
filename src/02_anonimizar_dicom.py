"""Anonimización básica de un archivo DICOM y verificación del resultado."""
import pydicom

RUTA_ENTRADA = "data/IMG00002.dcm"
RUTA_SALIDA = "data/IMG00002_anonimo.dcm"

# Tags a reemplazar: {nombre del tag: valor nuevo}
REEMPLAZOS = {
    "PatientName": "Anonimo",
    "PatientID": "000000",
    "PatientBirthDate": "",
}
# Tags opcionales que también pueden identificar (solo se vacían si existen)
A_VACIAR = ["PatientAddress", "InstitutionName", "ReferringPhysicianName"]

ds = pydicom.dcmread(RUTA_ENTRADA)
original = {tag: str(getattr(ds, tag, "")) for tag in REEMPLAZOS}

for tag, valor in REEMPLAZOS.items():
    setattr(ds, tag, valor)
for tag in A_VACIAR:
    if tag in ds:
        setattr(ds, tag, "")

ds.save_as(RUTA_SALIDA)

# Verificación
anon = pydicom.dcmread(RUTA_SALIDA)
print("=== VERIFICACIÓN ===")
for tag in REEMPLAZOS:
    print(f"{tag}: '{original[tag]}' -> '{getattr(anon, tag)}'")
print(f"Imagen intacta, dimensiones: {anon.pixel_array.shape}")
print("Anonimización completada.")
print("Nota: es básica; no cubre todos los tags (ver DICOM PS3.15).")
