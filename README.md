# Lectura y anonimización de imágenes DICOM

Práctica de la **FUESMEN**: lectura de metadatos DICOM, anonimización básica y visualización 2D/3D de volúmenes de resonancia magnética, todo en **Google Colab** (sin instalaciones locales).

**Autora:** Nadia Magali Robaldo

## Contenido

| Script | Descripción |
|---|---|
| `src/01_leer_dicom.py` | Lee un DICOM e imprime tags de identificación y de imagen |
| `src/02_anonimizar_dicom.py` | Anonimiza tags del paciente y verifica que la imagen quede intacta |
| `src/03_cortes_y_render3d.py` | Tres cortes (axial/coronal/sagital) y render 3D del volumen `MRHead.nrrd` |
| `src/04_cortes_interactivos_3d.py` | Planos ortogonales 3D con sliders interactivos |

## Uso en Colab

```python
!git clone https://github.com/<TU_USUARIO>/dicom-imagenes-medicas.git
%cd dicom-imagenes-medicas
!pip install -q -r requirements.txt
%cd src
%run 01_leer_dicom.py
```

Los scripts 03 y 04 buscan `MRHead*.nrrd` en tu Google Drive y guardan los resultados en una carpeta `salida`.

## Tecnologías
Python · pydicom · SimpleITK · scikit-image · Matplotlib · Plotly

## Resultados
Agregá aquí capturas (`output/MRH<img width="2250" height="750" alt="MRHead_tres_cortes" src="https://github.com/user-attachments/assets/c52f7dce-ea9f-4cd3-a5b3-2992dac456f6" />
ead_tres_cortes.png`) para mostrar el resultado.

## Aviso de privacidad
No se incluyen archivos DICOM originales. La anonimización implementada es **básica** y no reemplaza un perfil completo (DICOM PS3.15).
