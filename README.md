# App_monitoreo-sismos

Aplicación en **Python** y **Folium** enfocada en el seguimiento de sismos a nivel local y mundial, con énfasis en Colombia, capas geológicas y volcánicas, detección de enjambres sísmicos, consulta de altitud, simulación visual de ondas y alertas.

## Características principales
- **Capas geográficas en Folium:**
  - Acumulación de energía sísmica (`HeatMap`) con gradación de color.
  - Fallas tectónicas activas de Colombia consultadas desde el servicio GeoJSON del SGC.
  - Volcanes activos monitoreados y ciudades capitales de referencia.
  - Capas de enjambres sísmicos y sismos individuales enlazadas por referencia directa.
- **Actualización periódica ("En vivo"):** Refresco automático en el navegador cada 30 segundos combinando feeds de USGS, EMSC y eventos base de Colombia, con deduplicación por proximidad temporal y espacial.
- **Tabla interactiva con filtros y toggle:** Botón para mostrar u ocultar la tabla de eventos, filtro por magnitud mínima y búsqueda por lugar, volcán o fuente.
- **Análisis por zona:** Al hacer clic en cualquier punto del mapa se muestran coordenadas, altitud (`Open-Meteo`), distancia al volcán más cercano y estimación de actividad local.
- **Trazabilidad y alertas:** Visualización de secuencia de eventos cercanos (radio de 60 km), animación de ondas P/S, notificaciones *toast* y botón para activar/probar el audio de alerta.

## Estructura del proyecto
- `mapa_sismos.py`: Script principal en Python que consulta fallas del SGC, construye el mapa con Folium e inyecta la lógica interactiva en JavaScript.
- `requirements.txt`: Dependencias de Python (`requests`, `folium`).
- `.gitignore`: Exclusiones de archivos temporales, caché de Python y el HTML generado (`mapa_terremoto_alerta.html`).

## Instalación y ejecución
1. Instala las dependencias:
   ```bash
   pip install -r requirements.txt
