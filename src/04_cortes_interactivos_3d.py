"""MRHead.nrrd: planos ortogonales 3D con sliders interactivos (Plotly)."""
import os
import numpy as np
import SimpleITK as sitk
import plotly.graph_objects as go

from utils import montar_drive, buscar_archivo, carpeta_salida

PASO = 3  # factor de reducción: menor = más detalle, HTML más pesado

montar_drive()
ruta = buscar_archivo("mrhead", ".nrrd")
salida = carpeta_salida(ruta)

# Lectura y normalización a 0-255 (percentiles 1-99 para evitar outliers)
img = sitk.ReadImage(ruta)
vol = sitk.GetArrayFromImage(img).astype(float)  # (z, y, x)
sx, sy, sz = img.GetSpacing()                    # mm por vóxel
p1, p99 = np.percentile(vol, [1, 99])
vol = np.clip((vol - p1) / (p99 - p1), 0, 1) * 255

v = vol[::PASO, ::PASO, ::PASO].round().astype(int)
nz, ny, nx = v.shape
X = np.round(np.arange(nx) * sx * PASO, 1)
Y = np.round(np.arange(ny) * sy * PASO, 1)
Z = np.round(np.arange(nz) * sz * PASO, 1)


# Generadores de cada plano: devuelven (x, y, z, color)
def axial(k):
    xx, yy = np.meshgrid(X, Y)
    return xx, yy, np.full_like(xx, Z[k]), v[k]


def coronal(k):
    xx, zz = np.meshgrid(X, Z)
    return xx, np.full_like(xx, Y[k]), zz, v[:, k]


def sagital(k):
    yy, zz = np.meshgrid(Y, Z)
    return np.full_like(yy, X[k]), yy, zz, v[:, :, k]


planos = {
    "Axial (Z)": (axial, nz, Z),
    "Coronal (Y)": (coronal, ny, Y),
    "Sagital (X)": (sagital, nx, X),
}

# Un trace por posición; solo el central está visible al inicio
traces, grupos = [], {}
for nombre, (fn, n, _) in planos.items():
    idxs = list(range(0, n, 2))
    medio = min(idxs, key=lambda k: abs(k - n // 2))
    ids = []
    for k in idxs:
        x2, y2, z2, color = fn(k)
        traces.append(go.Surface(x=x2, y=y2, z=z2, surfacecolor=color,
                                 colorscale="gray", cmin=0, cmax=255,
                                 showscale=False, visible=(k == medio)))
        ids.append(len(traces) - 1)
    grupos[nombre] = (idxs, ids, medio)

# Un slider por plano, etiquetado en mm
sliders = []
for n, (nombre, (idxs, ids, medio)) in enumerate(grupos.items()):
    coords = planos[nombre][2]
    pasos = [dict(method="restyle",
                  args=[{"visible": [k == j for j in idxs]}, ids],
                  label=f"{coords[k]:.0f} mm") for k in idxs]
    sliders.append(dict(active=idxs.index(medio), steps=pasos,
                        currentvalue=dict(prefix=nombre + ": "),
                        pad=dict(t=30), y=-0.08 * n - 0.02, len=0.9))

fig = go.Figure(traces)
fig.update_layout(
    template="plotly_dark", title="MRHead - Cortes ortogonales 3D",
    height=850, sliders=sliders, margin=dict(b=250),
    scene=dict(aspectmode="data",
               xaxis_title="X - Izq/Der (mm)",
               yaxis_title="Y - Post/Ant (mm)",
               zaxis_title="Z - Inf/Sup (mm)"))

html = os.path.join(salida, "MRHead_cortes3D_interactivo.html")
fig.write_html(html, include_plotlyjs="cdn")
fig.show()
print("Guardado:", html)
