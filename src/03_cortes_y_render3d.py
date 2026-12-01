"""MRHead.nrrd: vista de tres cortes (axial, coronal, sagital) y render 3D."""
import os
import numpy as np
import SimpleITK as sitk
import matplotlib.pyplot as plt
import plotly.graph_objects as go
from skimage import measure

from utils import montar_drive, buscar_archivo, carpeta_salida

montar_drive()
ruta = buscar_archivo("mrhead", ".nrrd")
salida = carpeta_salida(ruta)
print("Archivo:", ruta)

# Lectura del volumen (orden de ejes: z, y, x)
img = sitk.ReadImage(ruta)
vol = sitk.GetArrayFromImage(img)
print("Shape:", vol.shape, "| Spacing:", img.GetSpacing())

# --- Tres cortes centrales ---
z, y, x = (s // 2 for s in vol.shape)
fig, ejes = plt.subplots(1, 3, figsize=(15, 5))
cortes = [("Axial", vol[z]), ("Coronal", vol[:, y]), ("Sagital", vol[:, :, x])]
for ax, (titulo, corte) in zip(ejes, cortes):
    ax.imshow(corte, cmap="gray", origin="upper" if titulo == "Axial" else "lower")
    ax.set_title(titulo)
    ax.axis("off")
plt.tight_layout()
png = os.path.join(salida, "MRHead_tres_cortes.png")
plt.savefig(png, dpi=150)
plt.show()

# --- Render 3D (marching cubes sobre volumen reducido) ---
sp = img.GetSpacing()[::-1]
vol_red = vol[::2, ::2, ::2].astype(float)
verts, caras, _, _ = measure.marching_cubes(
    vol_red, level=np.percentile(vol_red, 60),
    spacing=tuple(s * 2 for s in sp))

fig3d = go.Figure(go.Mesh3d(
    x=verts[:, 2], y=verts[:, 1], z=verts[:, 0],
    i=caras[:, 0], j=caras[:, 1], k=caras[:, 2],
    color="lightgray", flatshading=True))
fig3d.update_layout(title="MRHead - Render 3D", scene=dict(aspectmode="data"))
html = os.path.join(salida, "MRHead_render3D.html")
fig3d.write_html(html)
fig3d.show()

print("Guardado:", png, "|", html)
