# Detección de minería aluvial en el Bajo Cauca antioqueño

Este repositorio contiene el anteproyecto de investigación orientado a la detección de áreas intervenidas por minería aluvial mediante teledetección y aprendizaje automático.

## Área de estudio

Bajo Cauca antioqueño (Colombia)

## Metodología

1. Obtención de datos con Google Earth Engine  
2. Cálculo de índices espectrales (NDVI, NDWI)  
3. Construcción de dataset  
4. Clasificación supervisada (Random Forest) en Python  

## Estructura

- `anteproyecto.qmd`: documento académico  
- `src/`: scripts de procesamiento  
- `data/`: datos de ejemplo  

## Ejecución

```bash
pip install -r requirements.txt
python main.py