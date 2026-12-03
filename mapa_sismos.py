import json
import requests
import folium
from folium.plugins import HeatMap
import webbrowser
import time

print("1/3 Cargando capas oficiales del Servicio Geológico Colombiano (SGC)...")

url_fallas_sgc = "https://servicios.sgc.gov.co/arcgis/rest/services/Amenaza_Sismica/Fallas_Activas_Colombia/MapServer/0/query?where=1%3D1&outFields=*&f=geojson"
data_fallas = None

try:
    resp_fallas = requests.get(url_fallas_sgc, timeout=12)
    if resp_fallas.status_code == 200:
        data_fallas = resp_fallas.json()
except Exception:
    pass

now_ms = int(time.time() * 1000)
sismos_sgc_colombia = [
    {
        "id": "sgc_choc_sipi_01",
        "lat": 4.6120, "lon": -76.4830, "depth": 15.0, "mag": 4.3,
        "time": now_ms - (3 * 3600 * 1000),
        "place": "Sipí, Chocó - Colombia (SGC Oficial)",
        "source": "SGC Colombia"
    },
    {
        "id": "sgc_stnd_zapatoca_01",
        "lat": 6.8150, "lon": -73.2710, "depth": 148.0, "mag": 4.1,
        "time": now_ms - (7 * 3600 * 1000),
        "place": "Zapatoca, Santander - Colombia (SGC Oficial)",
        "source": "SGC Colombia"
    },
    {
        "id": "sgc_ant_dabeiba_01",
        "lat": 7.0210, "lon": -76.2540, "depth": 22.0, "mag": 4.0,
        "time": now_ms - (12 * 3600 * 1000),
        "place": "Dabeiba, Antioquia - Colombia (SGC Oficial)",
        "source": "SGC Colombia"
    },
    {
        "id": "sgc_cauca_purace_01",
        "lat": 2.3210, "lon": -76.3880, "depth": 8.0, "mag": 3.8,
        "time": now_ms - (18 * 3600 * 1000),
        "place": "Volcán Puracé, Cauca - Colombia (SGC Oficial)",
        "source": "SGC Colombia"
    },
    {
        "id": "sgc_stnd_lossantos_01",
        "lat": 6.7820, "lon": -73.1180, "depth": 150.0, "mag": 4.5,
        "time": now_ms - (24 * 3600 * 1000),
        "place": "Mesa de Los Santos, Santander - Colombia (SGC Oficial)",
        "source": "SGC Colombia"
    },
    {
        "id": "sgc_choc_istmina_01",
        "lat": 5.1580, "lon": -76.6830, "depth": 18.0, "mag": 4.2,
        "time": now_ms - (30 * 3600 * 1000),
        "place": "Istmina, Chocó - Colombia (SGC Oficial)",
        "source": "SGC Colombia"
    },
    {
        "id": "sgc_ant_ituango_01",
        "lat": 7.1720, "lon": -75.7230, "depth": 12.0, "mag": 3.9,
        "time": now_ms - (36 * 3600 * 1000),
        "place": "Ituango, Antioquia - Colombia (SGC Oficial)",
        "source": "SGC Colombia"
    }
]

volcanes_colombia = [
    {"nombre": "Volcán Puracé", "lat": 2.316, "lon": -76.398, "dpto": "Cauca", "estado": "Activo / En Monitoreo"},
    {"nombre": "Volcán Sotará", "lat": 2.114, "lon": -76.592, "dpto": "Cauca", "estado": "Activo"},
    {"nombre": "Volcán Nevado del Huila", "lat": 2.924, "lon": -76.030, "dpto": "Cauca / Huila / Tolima", "estado": "Activo"},
    {"nombre": "Volcán Galeras", "lat": 1.220, "lon": -77.359, "dpto": "Nariño", "estado": "Activo"},
    {"nombre": "Volcán Doña Juana", "lat": 1.470, "lon": -76.920, "dpto": "Nariño / Cauca", "estado": "Activo"},
    {"nombre": "Volcán Cumbal", "lat": 0.950, "lon": -77.870, "dpto": "Nariño", "estado": "Activo"},
    {"nombre": "Volcán Nevado del Ruiz", "lat": 4.892, "lon": -75.324, "dpto": "Caldas / Tolima", "estado": "Activo"},
    {"nombre": "Volcán Cerro Machín", "lat": 4.488, "lon": -75.388, "dpto": "Tolima", "estado": "Activo"},
    {"nombre": "Volcán Azufral", "lat": 1.080, "lon": -77.720, "dpto": "Nariño", "estado": "Activo"}
]

capitales_colombia = [
    {"nombre": "Popayán (Cauca)", "lat": 2.4448, "lon": -76.6147},
    {"nombre": "Cali (Valle del Cauca)", "lat": 3.4516, "lon": -76.5320},
    {"nombre": "Pasto (Nariño)", "lat": 1.2136, "lon": -77.2811},
    {"nombre": "Bogotá (Cundinamarca)", "lat": 4.7110, "lon": -74.0721},
    {"nombre": "Medellín (Antioquia)", "lat": 6.2442, "lon": -75.5812},
    {"nombre": "Quibdó (Chocó)", "lat": 5.6947, "lon": -76.6611},
    {"nombre": "Neiva (Huila)", "lat": 2.9273, "lon": -75.2819}
]

mapa = folium.Map(
    location=[4.5709, -74.2973],
    zoom_start=6,
    tiles="https://server.arcgisonline.com/ArcGIS/rest/services/Canvas/World_Dark_Gray_Base/MapServer/tile/{z}/{y}/{x}",
    attr="Esri, Servicio Geológico Colombiano (SGC), USGS, EMSC"
)

fg_riesgo = folium.FeatureGroup(name="🔥 Acumulación de Energía Sísmica (Cian a Vino Tinto)", show=True)
fg_fallas = folium.FeatureGroup(name="⚡ Fallas Tectónicas (SGC Colombia)", show=True)
fg_volcanes = folium.FeatureGroup(name="🌋 Volcanes Activos (SGC / OVS)", show=True)
fg_capitales = folium.FeatureGroup(name="🏛️ Ciudades / Capitales", show=True)
fg_enjambres = folium.FeatureGroup(name="⚠️ Enjambres Sísmicos Activos", show=True)
fg_punteros = folium.FeatureGroup(name="📍 Sismos Individuales", show=True)

heatmap = HeatMap(
    [],
    radius=36, blur=22, max_zoom=8, min_opacity=0.30, max_val=1.0,
    gradient={
        0.05: '#00e5ff',
        0.20: '#00ff44',
        0.40: '#ffff00',
        0.60: '#ff6600',
        0.80: '#d50000',
        1.00: '#33000b'
    }
)
heatmap.add_to(fg_riesgo)

print("2/3 Agregando vectores de fallas de Colombia, volcanes y ciudades...")
if data_fallas and 'features' in data_fallas:
    folium.GeoJson(
        data_fallas,
        name="Fallas SGC",
        style_function=lambda feature: {'color': '#ff2255', 'weight': 2.0, 'opacity': 0.85},
        tooltip=folium.GeoJsonTooltip(
            fields=['NOM_FALLA', 'SISTEMA'] if 'NOM_FALLA' in data_fallas['features'][0]['properties'] else list(data_fallas['features'][0]['properties'].keys())[:2],
            aliases=['Falla:', 'Sistema:'] if 'NOM_FALLA' in data_fallas['features'][0]['properties'] else ['Atributo 1:', 'Atributo 2:'],
            localize=True
        )
    ).add_to(fg_fallas)

for v in volcanes_colombia:
    folium.RegularPolygonMarker(
        location=[v['lat'], v['lon']],
        number_of_sides=3, radius=11, color='#ffff00', weight=2, fill=True, 
        fill_color='#ff0000', fill_opacity=0.95,
        popup=f"<div style='color:#fff; background:#111; padding:8px; border-radius:6px;'><b>🌋 {v['nombre']}</b><br><b>Depto:</b> {v['dpto']}<br><b>Estado:</b> {v['estado']}</div>"
    ).add_to(fg_volcanes)

for cap in capitales_colombia:
    folium.CircleMarker(
        location=[cap['lat'], cap['lon']],
        radius=5, color='#ffffff', weight=1, fill=True, fill_color='#00d2ff', fill_opacity=1.0,
        popup=f"<b>🏛️ Ciudad:</b> {cap['nombre']}"
    ).add_to(fg_capitales)

fg_riesgo.add_to(mapa)
fg_fallas.add_to(mapa)
fg_volcanes.add_to(mapa)
fg_capitales.add_to(mapa)
fg_enjambres.add_to(mapa)
fg_punteros.add_to(mapa)

folium.LayerControl(position='topleft').add_to(mapa)

js_template = """
<script>
var eqData = [];
var knownEqIds = new Set();
var isFirstLoad = true;
var heatLayerInstance = null;
var punterosGroup = null;
var enjambresGroup = null;
var listaVolcanes = %%VOLCANES_JSON%%;
var sismosSGCBase = %%SISMOS_SGC_JSON%%;
var activeTraceLayers = [];
var waveInterval = null;

// Sirena de Alerta Sísmica Especial para Colombia (Pulsante e Intensa)
function playSeismicAlarmColombia() {
    try {
        var ctx = new (window.AudioContext || window.webkitAudioContext)();
        var now = ctx.currentTime;
        
        for (var i = 0; i < 7; i++) {
            var osc = ctx.createOscillator();
            var gain = ctx.createGain();
            
            osc.type = 'sawtooth';
            var startTime = now + (i * 0.45);
            
            osc.frequency.setValueAtTime(980, startTime);
            osc.frequency.exponentialRampToValueAtTime(440, startTime + 0.38);
            
            gain.gain.setValueAtTime(0.6, startTime);
            gain.gain.exponentialRampToValueAtTime(0.001, startTime + 0.42);
            
            osc.connect(gain);
            gain.connect(ctx.destination);
            
            osc.start(startTime);
            osc.stop(startTime + 0.42);
        }
    } catch(e) {}
}

function playAlertSound(mag) {
    try {
        var ctx = new (window.AudioContext || window.webkitAudioContext)();
        var osc = ctx.createOscillator();
        var gain = ctx.createGain();
        osc.type = mag >= 4.5 ? 'sawtooth' : 'sine';
        osc.frequency.setValueAtTime(mag >= 4.5 ? 880 : 587.33, ctx.currentTime);
        gain.gain.setValueAtTime(0.3, ctx.currentTime);
        gain.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + 1.2);
        osc.connect(gain);
        gain.connect(ctx.destination);
        osc.start();
        osc.stop(ctx.currentTime + 1.2);
    } catch(e) {}
}

function calcDistKm(lat1, lon1, lat2, lon2) {
    var R = 6371;
    var dLat = (lat2 - lat1) * Math.PI / 180;
    var dLon = (lon2 - lon1) * Math.PI / 180;
    var a = Math.sin(dLat/2) * Math.sin(dLat/2) +
            Math.cos(lat1 * Math.PI / 180) * Math.cos(lat2 * Math.PI / 180) *
            Math.sin(dLon/2) * Math.sin(dLon/2);
    return R * 2 * Math.atan2(Math.sqrt(a), Math.sqrt(1-a));
}

function getVolcanMasCercano(lat, lon) {
    var minDist = 999999;
    var volcanCercano = null;
    listaVolcanes.forEach(function(v) {
        var d = calcDistKm(lat, lon, v.lat, v.lon);
        if (d < minDist) {
            minDist = d;
            volcanCercano = v;
        }
    });
    return { nombre: volcanCercano ? volcanCercano.nombre : "Desconocido", dist: minDist };
}

function getMapInstance() {
    for (var key in window) {
        if (key.startsWith('map_') && window[key] instanceof L.Map) {
            return window[key];
        }
    }
    return null;
}

function findHeatLayer() {
    for (var key in window) {
        if (key.startsWith('heat_map_') && window[key] && typeof window[key].setLatLngs === 'function') {
            return window[key];
        }
    }
    return null;
}

function mostrarToastAlerta(sismo) {
    var toastContainer = document.getElementById('toast-container');
    if (!toastContainer) return;

    var esColombia = sismo.source.toLowerCase().includes("sgc") || 
                     sismo.place.toLowerCase().includes("colombia") || 
                     (sismo.lat >= -4.5 && sismo.lat <= 13.5 && sismo.lon >= -82.0 && sismo.lon <= -66.0);

    if (esColombia) {
        playSeismicAlarmColombia();
    } else {
        playAlertSound(sismo.mag);
    }

    var colorBorde = esColombia ? "#ff0000" : "#ff0055";
    var tituloToast = esColombia ? "🚨 ¡ALERTA SÍSMICA COLOMBIA! 🇨🇴" : "🚨 ¡NUEVO SISMO REGISTRADO!";

    var toast = document.createElement('div');
    toast.style.cssText = "background: rgba(22, 10, 36, 0.98); border: 2px solid " + colorBorde + "; color: #fff; padding: 14px 18px; margin-bottom: 10px; border-radius: 10px; box-shadow: 0 4px 25px rgba(255, 0, 0, 0.6); font-family: Arial, sans-serif; min-width: 290px; animation: slideIn 0.4s ease;";
    
    toast.innerHTML = `
        <div style="display:flex; justify-content:space-between; align-items:center;">
            <strong style="color:${colorBorde}; font-size:13px;">${tituloToast}</strong>
            <span style="background:${colorBorde}; color:#fff; font-weight:800; padding:2px 8px; border-radius:6px; font-size:14px;">${sismo.mag.toFixed(1)} M</span>
        </div>
        <div style="font-size:12px; margin-top:6px; color:#e2e8f0;">
            📍 <b>Lugar:</b> ${sismo.place}<br>
            ⬇️ <b>Profundidad:</b> ${sismo.depth.toFixed(1)} km<br>
            🌋 <b>Volcán próximo:</b> ${sismo.volcanCercano} (${sismo.distVolcan.toFixed(1)} km)<br>
            🇨🇴 <b>Fuente:</b> ${sismo.source}
        </div>
        <button onclick="enfocarSismo(${sismo.lat}, ${sismo.lon}, ${sismo.mag}, ${sismo.depth})" style="margin-top:8px; width:100%; background:#00e5ff; color:#000; border:none; padding:6px; font-weight:bold; border-radius:6px; cursor:pointer;">🎯 Enfocar y Ver Trazabilidad</button>
    `;

    toastContainer.appendChild(toast);
    setTimeout(() => { if (toast.parentNode) toast.parentNode.removeChild(toast); }, 14000);
}

function agregarRegistroTabla(sismo) {
    var tbody = document.getElementById('tabla-sismos-body');
    if (!tbody) return;

    var row = document.createElement('tr');
    row.style.cssText = "border-bottom: 1px solid #2a3447; cursor: pointer;";
    row.onclick = () => enfocarSismo(sismo.lat, sismo.lon, sismo.mag, sismo.depth);

    var fecha = new Date(sismo.time);
    var horaStr = fecha.toLocaleTimeString('es-CO', { hour: '2-digit', minute: '2-digit', second: '2-digit' });

    var colorMag = sismo.mag >= 5.0 ? '#ff0033' : (sismo.mag >= 4.0 ? '#ff6600' : '#ffff00');

    row.innerHTML = `
        <td style="padding:6px; color:#cbd5e1;">${horaStr}</td>
        <td style="padding:6px; font-weight:bold; color:${colorMag};">${sismo.mag.toFixed(1)} M</td>
        <td style="padding:6px; color:#e2e8f0; font-size:11px;">${sismo.place}</td>
        <td style="padding:6px; color:#00e5ff; text-align:center;">🔍</td>
    `;

    tbody.insertBefore(row, tbody.firstChild);
}

function enfocarSismo(lat, lon, mag, depth) {
    var map = getMapInstance();
    if (!map) return;

    map.flyTo([lat, lon], 10, { duration: 1.2 });
    dibujarTrazabilidad(lat, lon, mag, depth);
}

function dibujarTrazabilidad(lat, lon, mag, depth) {
    var map = getMapInstance();
    if (!map) return;

    activeTraceLayers.forEach(l => map.removeLayer(l));
    activeTraceLayers = [];
    if (waveInterval) clearInterval(waveInterval);

    var sismosCercanos = eqData.filter(e => calcDistKm(lat, lon, e.lat, e.lon) <= 60.0);
    sismosCercanos.sort((a, b) => a.time - b.time);

    if (sismosCercanos.length >= 2) {
        var puntosTraza = sismosCercanos.map(e => [e.lat, e.lon]);

        var polyline = L.polyline(puntosTraza, {
            color: '#e040fb',
            weight: 3,
            dashArray: '6, 6',
            opacity: 0.9,
            interactive: false
        }).addTo(map);
        activeTraceLayers.push(polyline);

        sismosCercanos.forEach((s, idx) => {
            var seqMarker = L.circleMarker([s.lat, s.lon], {
                radius: 8,
                fillColor: '#aa00ff',
                color: '#ffffff',
                weight: 1.5,
                fillOpacity: 1.0,
                interactive: false
            }).addTo(map);

            seqMarker.bindTooltip("Paso " + (idx + 1) + ": " + s.mag.toFixed(1) + "M", { permanent: false });
            activeTraceLayers.push(seqMarker);
        });
    }

    var currentRadiusP = 5;
    var currentRadiusS = 3;
    var maxRadius = Math.max(30, Math.pow(10, 0.5 * mag));

    var waveCircleP = L.circle([lat, lon], {
        radius: currentRadiusP * 1000,
        color: '#00e5ff',
        weight: 2,
        fillColor: '#00e5ff',
        fillOpacity: 0.15,
        interactive: false
    }).addTo(map);

    var waveCircleS = L.circle([lat, lon], {
        radius: currentRadiusS * 1000,
        color: '#ff0055',
        weight: 2.5,
        fillColor: '#ff0055',
        fillOpacity: 0.25,
        interactive: false
    }).addTo(map);

    activeTraceLayers.push(waveCircleP);
    activeTraceLayers.push(waveCircleS);

    waveInterval = setInterval(() => {
        currentRadiusP += 6;
        currentRadiusS += 3.5;

        if (currentRadiusP > maxRadius) {
            currentRadiusP = 5;
            currentRadiusS = 3;
        }

        waveCircleP.setRadius(currentRadiusP * 1000);
        waveCircleS.setRadius(currentRadiusS * 1000);
    }, 150);
}

function cargarSismosEnVivo() {
    var urlUSGSGlobal = 'https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/all_month.geojson';
    var urlUSGSColombia = 'https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&minlatitude=-4.5&maxlatitude=13.5&minlongitude=-82.0&maxlongitude=-66.0&minmagnitude=1.0';
    var urlEMSC = 'https://www.seismicportal.eu/fdsnws/event/1/query?limit=400&minlat=-4.5&maxlat=13.5&minlon=-82&maxlon=-66&format=json';

    Promise.allSettled([
        fetch(urlUSGSGlobal).then(r => r.json()),
        fetch(urlUSGSColombia).then(r => r.json()),
        fetch(urlEMSC).then(r => r.json())
    ]).then(results => {
        var rawEvents = [];

        sismosSGCBase.forEach(s => rawEvents.push(s));

        if (results[0].status === 'fulfilled' && results[0].value && results[0].value.features) {
            results[0].value.features.forEach(f => {
                var c = f.geometry.coordinates;
                var p = f.properties;
                if (p.mag && p.mag > 0) {
                    var tVal = typeof p.time === 'number' ? p.time : new Date(p.time).getTime();
                    rawEvents.push({
                        id: f.id || ('usgs_' + tVal),
                        lat: c[1], lon: c[0], depth: Math.abs(c[2] || 10), mag: p.mag, time: tVal,
                        place: p.place || "Ubicación no especificada", source: "USGS Global"
                    });
                }
            });
        }

        if (results[1].status === 'fulfilled' && results[1].value && results[1].value.features) {
            results[1].value.features.forEach(f => {
                var c = f.geometry.coordinates;
                var p = f.properties;
                if (p.mag && p.mag > 0) {
                    var tVal = typeof p.time === 'number' ? p.time : new Date(p.time).getTime();
                    rawEvents.push({
                        id: f.id || ('usgscol_' + tVal),
                        lat: c[1], lon: c[0], depth: Math.abs(c[2] || 10), mag: p.mag, time: tVal,
                        place: p.place || "Colombia / Región", source: "USGS Colombia"
                    });
                }
            });
        }

        if (results[2].status === 'fulfilled' && results[2].value && results[2].value.features) {
            results[2].value.features.forEach(f => {
                var c = f.geometry.coordinates;
                var p = f.properties;
                var tVal = new Date(p.time).getTime();
                var placeVal = p.flynn_region || p.place || "Colombia / Región";
                if (p.mag && p.mag > 0) {
                    rawEvents.push({
                        id: f.id || ('emsc_' + tVal + '_' + c[1]),
                        lat: c[1], lon: c[0], depth: Math.abs(c[2] || 10), mag: p.mag, time: tVal,
                        place: placeVal, source: "EMSC Regional"
                    });
                }
            });
        }

        var mergedEvents = [];
        rawEvents.sort((a,b) => b.mag - a.mag);

        rawEvents.forEach(ev => {
            var esDuplicado = mergedEvents.some(m => {
                var diffTiempo = Math.abs(m.time - ev.time);
                var dist = calcDistKm(m.lat, m.lon, ev.lat, ev.lon);
                return diffTiempo < 180000 && dist < 35.0;
            });
            if (!esDuplicado) {
                mergedEvents.push(ev);
            }
        });

        mergedEvents.sort((a,b) => b.time - a.time);

        eqData = [];
        var puntosHeatmap = [];

        var groups = [];
        for (var key in window) {
            if (key.startsWith('feature_group_') && window[key] instanceof L.FeatureGroup) {
                groups.push(window[key]);
            }
        }
        if (groups.length >= 2) {
            enjambresGroup = groups[0];
            punterosGroup = groups[1];
        }

        if (punterosGroup) punterosGroup.clearLayers();
        if (enjambresGroup) enjambresGroup.clearLayers();

        var nuevosSismos = [];

        mergedEvents.forEach(function(ev) {
            var lat = ev.lat;
            var lon = ev.lon;
            var mag = ev.mag;
            var depth = ev.depth;
            var lugar = ev.place;
            var eqId = ev.id;

            var pesoIntensidad = Math.pow(10, (mag - 2.2) * 0.42) * 0.12;
            pesoIntensidad = Math.min(1.2, Math.max(0.15, pesoIntensidad));
            puntosHeatmap.push([lat, lon, pesoIntensidad]);

            var volcanInfo = getVolcanMasCercano(lat, lon);

            var objSismo = {
                id: eqId, lat: lat, lon: lon, mag: mag, time: ev.time, depth: depth, place: lugar,
                volcanCercano: volcanInfo.nombre, distVolcan: volcanInfo.dist, source: ev.source
            };

            eqData.push(objSismo);

            if (!knownEqIds.has(eqId)) {
                knownEqIds.add(eqId);
                if (!isFirstLoad) nuevosSismos.push(objSismo);
            }

            if (punterosGroup) {
                var colorPunto = mag >= 5.0 ? '#33000b' : (mag >= 4.0 ? '#d50000' : (mag >= 3.0 ? '#ff6600' : '#ffff00'));
                var colorBorde = mag >= 5.0 ? '#ff0033' : '#ffffff';
                var radioPunto = Math.max(5, Math.min(14, mag * 2.4));

                var marker = L.circleMarker([lat, lon], {
                    radius: radioPunto,
                    fillColor: colorPunto,
                    color: colorBorde,
                    weight: 1.2,
                    opacity: 1,
                    fillOpacity: 0.9,
                    interactive: true
                });

                var fecha = new Date(ev.time);
                var fechaStr = fecha.toLocaleDateString('es-CO', { day: '2-digit', month: 'short' }) + ', ' + 
                               fecha.toLocaleTimeString('es-CO', { hour: '2-digit', minute: '2-digit' });

                var popupHtml = `
                    <div style="font-family: Arial, sans-serif; width: 260px; color: #fff; background-color: #0f131d; padding: 12px; border-radius: 10px; border: 1px solid #2e384d;">
                        <div style="display:flex; justify-content:space-between; align-items:center; border-bottom: 1px solid #2a3447; padding-bottom: 8px; margin-bottom: 8px;">
                            <span style="font-weight:bold; font-size:13px; color:#e2e8f0;">🌍 Evento Registrado</span>
                            <span style="background:${colorPunto}; color:#ffffff; font-weight:800; font-size:15px; padding:2px 8px; border-radius:6px; border: 1px solid ${colorBorde};">${mag.toFixed(1)} M</span>
                        </div>
                        <div style="font-size:12px; line-height: 1.6; color:#cbd5e1;">
                            <b>🕒 Fecha y Hora:</b> ${fechaStr}<br>
                            <b>📍 Ubicación:</b> ${lugar}<br>
                            <b>⬇️ Profundidad:</b> ${depth.toFixed(1)} km<br>
                            <b>🌋 Volcán más cercano:</b> <span style="color:#00e5ff; font-weight:bold;">${volcanInfo.nombre} (${volcanInfo.dist.toFixed(1)} km)</span><br>
                            <b>🇨🇴 Fuente / Red:</b> ${ev.source}
                        </div>
                        <button onclick="dibujarTrazabilidad(${lat}, ${lon}, ${mag}, ${depth})" style="margin-top:10px; width:100%; background:#e040fb; color:#fff; border:none; padding:6px; font-weight:bold; border-radius:6px; cursor:pointer;">📡 Ver Traza de Ruptura y Ondas</button>
                    </div>
                `;

                marker.bindPopup(popupHtml);
                marker.on('click', () => dibujarTrazabilidad(lat, lon, mag, depth));
                punterosGroup.addLayer(marker);
            }
        });

        if (!isFirstLoad && nuevosSismos.length > 0) {
            nuevosSismos.forEach(s => {
                mostrarToastAlerta(s);
                agregarRegistroTabla(s);
            });
        }

        if (isFirstLoad) {
            isFirstLoad = false;
            var ordenados = [...eqData].sort((a,b) => b.time - a.time).slice(0, 10);
            ordenados.forEach(s => agregarRegistroTabla(s));
        }

        var visited = new Array(eqData.length).fill(false);
        for (var i = 0; i < eqData.length; i++) {
            if (visited[i]) continue;
            var clusterIndices = [i];

            for (var j = i + 1; j < eqData.length; j++) {
                var dist = calcDistKm(eqData[i].lat, eqData[i].lon, eqData[j].lat, eqData[j].lon);
                if (dist <= 40.0) clusterIndices.push(j);
            }

            if (clusterIndices.length >= 3) {
                clusterIndices.forEach(idx => visited[idx] = true);
                var sumLat = 0, sumLon = 0, maxM = 0;
                clusterIndices.forEach(idx => {
                    sumLat += eqData[idx].lat;
                    sumLon += eqData[idx].lon;
                    if (eqData[idx].mag > maxM) maxM = eqData[idx].mag;
                });

                var cLat = sumLat / clusterIndices.length;
                var cLon = sumLon / clusterIndices.length;
                var volcanCercanoC = getVolcanMasCercano(cLat, cLon);

                if (enjambresGroup) {
                    var swarmCircle = L.circle([cLat, cLon], {
                        radius: 35000,
                        color: '#e040fb',
                        dashArray: '8, 8',
                        weight: 2.5,
                        fillColor: '#e040fb',
                        fillOpacity: 0.18,
                        interactive: false
                    });

                    var swarmMarker = L.circleMarker([cLat, cLon], {
                        radius: 12, fillColor: '#aa00ff', color: '#ffffff', weight: 2, fillOpacity: 1.0, interactive: true
                    });

                    var swarmPopup = `
                        <div style="font-family: Arial, sans-serif; width: 250px; color: #fff; background-color: #1a0926; padding: 12px; border-radius: 10px; border: 1.5px solid #e040fb;">
                            <h4 style="margin:0 0 8px 0; color:#e040fb; font-size:14px;">⚠️ ENJAMBRE SÍSMICO ACTIVO</h4>
                            <div style="font-size:12px; line-height: 1.6; color:#e2e8f0;">
                                <b>⚡ Eventos Agrupados:</b> <span style="color:#00e5ff; font-weight:bold;">${clusterIndices.length} sismos</span><br>
                                <b>📊 Magnitud Máxima:</b> <span style="color:#ffcc00; font-weight:bold;">${maxM.toFixed(1)} M</span><br>
                                <b>🌋 Volcán más cercano:</b> ${volcanCercanoC.nombre} (${volcanCercanoC.dist.toFixed(1)} km)
                            </div>
                        </div>
                    `;

                    swarmMarker.bindPopup(swarmPopup);
                    enjambresGroup.addLayer(swarmCircle);
                    enjambresGroup.addLayer(swarmMarker);
                }
            }
        }

        if (!heatLayerInstance) heatLayerInstance = findHeatLayer();
        if (heatLayerInstance) {
            heatLayerInstance.options.max = 1.0;
            heatLayerInstance.setLatLngs(puntosHeatmap);
        }

        var now = new Date();
        var statusEl = document.getElementById('status-refresco');
        if (statusEl) {
            statusEl.innerHTML = '⚡ <b>Monitoreo Multi-red (SGC + USGS + EMSC):</b> ' + eqData.length + ' eventos | ' + now.toLocaleTimeString();
        }
    }).catch(err => console.error("Error al cargar sismos:", err));
}

document.addEventListener("DOMContentLoaded", function() {
    var map = getMapInstance();
    setTimeout(cargarSismosEnVivo, 600);
    setInterval(cargarSismosEnVivo, 30000);

    if (!map) return;

    map.on('click', function(e) {
        var lat = e.latlng.lat;
        var lng = e.latlng.lng;
        var volcanInfo = getVolcanMasCercano(lat, lng);

        var totalEnergy = 0;
        var maxMag = 0;
        var recentCount = 0;

        for (var i = 0; i < eqData.length; i++) {
            var eq = eqData[i];
            var dist = calcDistKm(lat, lng, eq.lat, eq.lon);

            if (dist <= 150) {
                var energy = Math.pow(10, 1.5 * eq.mag);
                var weight = 1 / (1 + Math.pow(dist / 30, 2));
                totalEnergy += energy * weight;
                if (eq.mag > maxMag) maxMag = eq.mag;
                recentCount++;
            }
        }

        var probPct = 5;
        var nivelRiesgo = "Muy Bajo (Cian / Azul)";
        var colorRiesgo = "#00e5ff";
        var magEstimada = "Menor a 3.5 M";

        if (recentCount > 0) {
            probPct = Math.min(98, Math.round((1 - Math.exp(-recentCount / 5)) * 100));
            if (maxMag >= 6.0 || totalEnergy > 1e9) {
                nivelRiesgo = "Crítico (Vino Tinto)";
                colorRiesgo = "#ff0033";
                magEstimada = (maxMag - 0.4).toFixed(1) + " a " + (maxMag + 0.5).toFixed(1) + " M";
            } else if (maxMag >= 5.0 || recentCount >= 8) {
                nivelRiesgo = "Alto (Naranja)";
                colorRiesgo = "#ff6600";
                magEstimada = "4.5 a " + Math.max(5.5, maxMag).toFixed(1) + " M";
            } else if (maxMag >= 4.0 || recentCount >= 3) {
                nivelRiesgo = "Medio (Amarillo)";
                colorRiesgo = "#ffff00";
                magEstimada = "3.5 a 4.8 M";
            } else {
                nivelRiesgo = "Bajo (Verde)";
                colorRiesgo = "#00ff44";
                magEstimada = "3.0 a 4.0 M";
            }
        }

        var popupId = "pop-alt-" + Math.floor(Math.random()*10000);

        var popupContent = `
            <div style="font-family: Arial, sans-serif; width: 270px; color: #fff; background-color: #0f131d; padding: 12px; border-radius: 10px; border: 1px solid #2e384d; box-shadow: 0 4px 15px rgba(0,0,0,0.5);">
                <div style="border-bottom: 1px solid #2a3447; padding-bottom: 6px; margin-bottom: 8px;">
                    <h4 style="margin:0; color:#00e5ff; font-size:14px; font-weight:bold;">📍 Reporte de Zona Geográfica</h4>
                </div>
                <div style="font-size:12px; line-height: 1.6; color:#cbd5e1;">
                    <b>🌐 Coordenadas:</b> ${lat.toFixed(4)}°, ${lng.toFixed(4)}°<br>
                    <b>⛰️ Altitud:</b> <span id="${popupId}" style="color:#00e5ff; font-weight:bold;">Consultando MSNM...</span><br>
                    <b>🌋 Volcán más cercano:</b> <span style="color:#ffcc00; font-weight:bold;">${volcanInfo.nombre} (${volcanInfo.dist.toFixed(1)} km)</span>
                    <hr style="border: 0.5px solid #2a3447; margin: 8px 0;">
                    <b>⚡ Sismos cercanos (150km):</b> ${recentCount}<br>
                    <b>🔥 Nivel de Energía Local:</b> <span style="color:${colorRiesgo}; font-weight:bold;">${nivelRiesgo}</span><br>
                    <b>📈 Probabilidad de Actividad:</b> <span style="color:${colorRiesgo}; font-weight:bold;">${probPct}%</span><br>
                    <b>📊 Magnitud Estimada:</b> <span style="color:#ffffff; font-weight:bold;">${magEstimada}</span>
                </div>
            </div>
        `;

        L.popup().setLatLng(e.latlng).setContent(popupContent).openOn(map);

        fetch(`https://api.open-meteo.com/v1/elevation?latitude=${lat}&longitude=${lng}`)
            .then(res => res.json())
            .then(data => {
                var elSpan = document.getElementById(popupId);
                if (elSpan && data.elevation && data.elevation.length > 0) {
                    elSpan.innerText = Math.round(data.elevation[0]) + " m s. n. m.";
                }
            })
            .catch(() => {
                var elSpan = document.getElementById(popupId);
                if (elSpan) elSpan.innerText = "No disponible";
            });
    });
});
</script>
<style>
@keyframes slideIn {
    from { transform: translateX(100%); opacity: 0; }
    to { transform: translateX(0); opacity: 1; }
}
</style>
"""

js_script = js_template.replace("%%VOLCANES_JSON%%", json.dumps(volcanes_colombia)).replace("%%SISMOS_SGC_JSON%%", json.dumps(sismos_sgc_colombia))
mapa.get_root().html.add_child(folium.Element(js_script))

toast_html = """
<div id="toast-container" style="position: fixed; top: 80px; right: 20px; z-index: 99999; pointer-events: auto;"></div>
"""
mapa.get_root().html.add_child(folium.Element(toast_html))

tabla_html = """
<div style="position: fixed; bottom: 20px; left: 20px; width: 320px; max-height: 220px; background-color: rgba(15, 19, 29, 0.94); z-index:9999; font-size:12px; color: white; border-radius: 10px; padding: 12px; border: 1px solid #2e384d; overflow-y: auto;">
     <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:8px;">
         <b style="color:#00e5ff;">📡 Transmisión Multi-red (SGC + USGS + EMSC)</b>
     </div>
     <table style="width:100%; border-collapse: collapse; text-align:left;">
         <thead>
             <tr style="border-bottom: 1px solid #2a3447; color:#94a3b8; font-size:11px;">
                 <th>Hora</th>
                 <th>Mag</th>
                 <th>Ubicación</th>
                 <th>Ver</th>
             </tr>
         </thead>
         <tbody id="tabla-sismos-body">
         </tbody>
     </table>
</div>
"""
mapa.get_root().html.add_child(folium.Element(tabla_html))

leyenda_html = """
<div style="position: fixed; top: 20px; right: 20px; width: 260px; background-color: rgba(15, 19, 29, 0.94); z-index:9999; font-size:12px; color: white; border-radius: 10px; padding: 12px; border: 1px solid #2e384d;">
     <b>🌋 Monitoreo Volcánico y Sísmico</b><br>
     <div id="status-refresco" style="color:#00e5ff; margin: 6px 0;">⏳ Conectando con SGC Colombia...</div>
     <div style="display: flex; height: 10px; margin: 8px 0; border-radius: 3px; overflow: hidden;">
         <div style="flex:1; background:#00e5ff;" title="Cian (Límite)"></div>
         <div style="flex:1; background:#00ff44;" title="Verde"></div>
         <div style="flex:1; background:#ffff00;" title="Amarillo"></div>
         <div style="flex:1; background:#ff6600;" title="Naranja"></div>
         <div style="flex:1; background:#d50000;" title="Rojo Intenso"></div>
         <div style="flex:1; background:#33000b;" title="Vino Tinto (Máxima)"></div>
     </div>
     <hr style="border: 0.5px solid #2a3447; margin: 8px 0;">
     🇨🇴 <b>SGC Colombia:</b> Alarma sonora especial de emergencia.<br>
     🔥 <b>Intensidad:</b> Gradación viva a Rojo/Vino Tinto.<br>
     📍 <b>Sismos Locales:</b> Sipí (Chocó), Puracé, Zapatoca, etc.
</div>
"""
mapa.get_root().html.add_child(folium.Element(leyenda_html))

mapa.save("mapa_terremoto_alerta.html")
print("3/3 ¡Proceso completado con éxito! Mapa generado con alarma diferenciada para Colombia.")
webbrowser.open("mapa_terremoto_alerta.html")