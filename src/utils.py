"""Funciones auxiliares compartidas (pensadas para Google Colab)."""
import os

DRIVE_RAIZ = "/content/drive/MyDrive"


def montar_drive():
    """Monta Google Drive en Colab (no hace nada si ya está montado)."""
    from google.colab import drive
    drive.mount("/content/drive")


def buscar_archivo(prefijo, extension, raiz=DRIVE_RAIZ):
    """Busca el primer archivo que empiece con `prefijo` y termine en `extension`."""
    for carpeta, subdirs, archivos in os.walk(raiz):
        subdirs[:] = [d for d in subdirs if not d.startswith(".")]  # ignora ocultas/papelera
        for nombre in archivos:
            n = nombre.lower()
            if n.startswith(prefijo.lower()) and n.endswith(extension.lower()):
                return os.path.join(carpeta, nombre)
    raise FileNotFoundError(f"No se encontró '{prefijo}*{extension}' en {raiz}")


def carpeta_salida(ruta_entrada):
    """Devuelve (y crea) la carpeta 'salida' junto a la carpeta del archivo de entrada."""
    padre = os.path.dirname(os.path.dirname(ruta_entrada))
    existente = [d for d in os.listdir(padre) if d.lower() == "salida"]
    destino = os.path.join(padre, existente[0] if existente else "salida")
    os.makedirs(destino, exist_ok=True)
    return destino
