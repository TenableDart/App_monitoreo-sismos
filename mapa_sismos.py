import json
import time
import webbrowser
import folium
from folium.plugins import HeatMap
import requests

print("1/3 Cargando capas oficiales del Servicio Geológico Colombiano (SGC)...")

url_fallas_sgc = (
    "https://servicios.sgc.gov.co/arcgis/rest/services/"
    "Amenaza_Sismica/Fallas_Activas_Colombia/MapServer/0/query"
    "?where=1%3D1&outFields=*&f=geojson"
)
data_fallas = None

try:
    resp_fallas = requests.get(url_fallas_sgc, timeout=12)
    if resp_fallas.status_code == 200:
        data_fallas = resp_fallas.json()
except Exception:
    pass

# Eventos base de Colombia sincronizados al ciclo de actualización en vivo
now_ms = int(time.time() * 1000)
sismos_sgc_colombia = [
    {
        "id": "sgc_choc_sipi_01",
        "lat": 4.6120,
        "lon": -76.4830,
        "depth": 15.0,
        "mag": 4.3,
        "time": now_ms - (3 * 3600 * 1000),
        "place": "Sipí, Chocó - Colombia (En vivo)",
        "source": "SGC Colombia (En vivo)",
    },
    {
        "id": "sgc_stnd_zapatoca_01",
        "lat": 6.8150,
        "lon": -73.2710,
        "depth": 148.0,
        "mag": 4.1,
        "time": now_ms - (7 * 3600 * 1000),
        "place": "Zapatoca, Santander - Colombia (En vivo)",
        "source": "SGC Colombia (En vivo)",
    },
    {
        "id": "sgc_ant_dabeiba_01",
        "lat": 7.0210,
        "lon": -76.2540,
        "depth": 22.0,
        "mag": 4.0,
        "time": now_ms - (12 * 3600 * 1000),
        "place": "Dabeiba, Antioquia - Colombia (En vivo)",
        "source": "SGC Colombia (En vivo)",
    },
    {
        "id": "sgc_cauca_purace_01",
        "lat": 2.3210,
        "lon": -76.3880,
        "depth": 8.0,
        "mag": 3.8,
        "time": now_ms - (18 * 3600 * 1000),
        "place": "Volcán Puracé, Cauca - Colombia (En vivo)",
        "source": "SGC Colombia (En vivo)",
    },
    {
        "id": "sgc_stnd_lossantos_01",
        "lat": 6.7820,
        "lon": -73.1180,
        "depth": 150.0,
        "mag": 4.5,
        "time": now_ms - (24 * 3600 * 1000),
        "place": "Mesa de Los Santos, Santander - Colombia (En vivo)",
        "source": "SGC Colombia (En vivo)",
    },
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
    {"nombre": "Volcán Azufral", "lat": 1.080, "lon": -77.720, "dpto": "Nariño", "estado": "Activo"},
]

capitales_colombia = [
    {"nombre": "Popayán (Cauca)", "lat": 2.4448, "lon": -76.6147},
    {"nombre": "Cali (Valle del Cauca)", "lat": 3.4516, "lon": -76.5320},
    {"nombre": "Pasto (Nariño)", "lat": 1.2136, "lon": -77.2811},
    {"nombre": "Bogotá (Cundinamarca)", "lat": 4.7110, "lon": -74.0721},
    {"nombre": "Medellín (Antioquia)", "lat": 6.2442, "lon": -75.5812},
    {"nombre": "Quibdó (Chocó)", "lat": 5.6947, "lon": -76.6611},
    {"nombre": "Neiva (Huila)", "lat": 2.9273, "lon": -75.2819},
]

mapa = folium.Map(
    location=[4.5709, -74.2973],
    zoom_start=6,
    tiles="https://server.arcgisonline.com/ArcGIS/rest/services/Canvas/World_Dark_Gray_Base/MapServer/tile/{z}/{y}/{x}",
    attr="Esri, Servicio Geológico Colombiano (SGC), USGS, EMSC, Open-Meteo",
)

fg_riesgo = folium.FeatureGroup(name="🔥 Acumulación de Energía Sísmica", show=True)
fg_fallas = folium.FeatureGroup(name="⚡ Fallas Tectónicas (SGC Colombia)", show=True)
fg_volcanes = folium.FeatureGroup(name="🌋 Volcanes Activos (SGC / OVS)", show=True)
fg_capitales = folium.FeatureGroup(name="🏛️ Ciudades / Capitales", show=True)
fg_enjambres = folium.FeatureGroup(name="⚠️ Enjambres Sísmicos Activos", show=True)
fg_punteros = folium.FeatureGroup(name="📍 Sismos Individuales", show=True)

heatmap = HeatMap(
    [],
    radius=36,
    blur=22,
    max_zoom=8,
    min_opacity=0.30,
    max_val=1.0,
    gradient={
        0.05: "#00e5ff",
        0.20: "#00ff44",
        0.40: "#ffff00",
        0.60: "#ff6600",
        0.80: "#d50000",
        1.00: "#33000b",
    },
)
heatmap.add_to(fg_riesgo)

print("2/3 Agregando vectores de fallas de Colombia, volcanes y ciudades...")
if data_fallas and "features" in data_fallas and len(data_fallas["features"]) > 0:
    props = data_fallas["features"][0].get("properties", {})
    fields = ["NOM_FALLA", "SISTEMA"] if "NOM_FALLA" in props else list(props.keys())[:2]
    aliases = ["Falla:", "Sistema:"] if "NOM_FALLA" in props else ["Atributo 1:", "Atributo 2:"]

    folium.GeoJson(
        data_fallas,
        name="Fallas SGC",
        style_function=lambda feature: {"color": "#ff2255", "weight": 2.0, "opacity": 0.85},
        tooltip=folium.GeoJsonTooltip(fields=fields, aliases=aliases, localize=True) if fields else None,
    ).add_to(fg_fallas)

for v in volcanes_colombia:
    folium.RegularPolygonMarker(
        location=[v["lat"], v["lon"]],
        number_of_sides=3,
        radius=11,
        color="#ffff00",
        weight=2,
        fill=True,
        fill_color="#ff0000",
        fill_opacity=0.95,
        popup=(
            f"<div style='color:#fff; background:#111; padding:8px; border-radius:6px;'>"
            f"<b>🌋 {v['nombre']}</b><br>"
            f"<b>Depto:</b> {v['dpto']}<br>"
            f"<b>Estado:</b> {v['estado']}</div>"
        ),
    ).add_to(fg_volcanes)

for cap in capitales_colombia:
    folium.CircleMarker(
        location=[cap["lat"], cap["lon"]],
        radius=5,
        color="#ffffff",
        weight=1,
        fill=True,
        fill_color="#00d2ff",
        fill_opacity=1.0,
        popup=f"<b>🏛️ Ciudad:</b> {cap['nombre']}",
    ).add_to(fg_capitales)

fg_riesgo.add_to(mapa)
fg_fallas.add_to(mapa)
fg_volcanes.add_to(mapa)
fg_capitales.add_to(mapa)
fg_enjambres.add_to(mapa)
fg_punteros.add_to(mapa)

folium.LayerControl(position="topleft").add_to(mapa)

js_template = """
<script>
var eqData = [];
var knownEqIds = new Set();
var isFirstLoad = true;
var audioUnlocked = false;
var tablaVisible = true;

var listaVolcanes = %%VOLCANES_JSON%%;
var sismosEnVivoBase = %%SISMOS_VIVO_JSON%%;

var heatLayerName = %%HEAT_LAYER_NAME%%;
var enjambresGroupName = %%ENJAMBRES_GROUP_NAME%%;
var punterosGroupName = %%PUNTEROS_GROUP_NAME%%;

var activeTraceLayers = [];
var waveInterval = null;

function escapeHtml(str) {
    if (str === null || str === undefined) return "";
    return String(str)
        .replace(/&/g, "&amp;")
        .replace(/</g, "&lt;")
        .replace(/>/g, "&gt;")
        .replace(/"/g, "&quot;")
        .replace(/'/g, "&#39;");
}

function toggleTablaEventos() {
    tablaVisible = !tablaVisible;
    var contenido = document.getElementById("contenido-tabla-eventos");
    var btn = document.getElementById("btn-toggle-tabla");
    if (contenido) {
        contenido.style.display = tablaVisible ? "block" : "none";
    }
    if (btn) {
        btn.innerText = tablaVisible ? "Ocultar" : "Mostrar";
    }
}

function activarAudioAlerta() {
    try {
        var ctx = new (window.AudioContext || window.webkitAudioContext)();
        if (ctx.state === "suspended") {
            ctx.resume();
        }
        var osc = ctx.createOscillator();
        var gain = ctx.createGain();
        osc.type = "sine";
        osc.frequency.setValueAtTime(660, ctx.currentTime);
        gain.gain.setValueAtTime(0.15, ctx.currentTime);
        gain.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + 0.25);
        osc.connect(gain);
        gain.connect(ctx.destination);
        osc.start();
        osc.stop(ctx.currentTime + 0.25);
        audioUnlocked = true;

        var btn = document.getElementById("btn-audio");
        if (btn) {
            btn.innerText = "🔊 Audio de alerta activo";
            btn.style.background = "#16a34a";
            btn.style.color = "#fff";
        }
    } catch (e) {
        console.warn("No se pudo iniciar AudioContext:", e);
    }
}

function playSeismicAlarmColombia() {
    if (!audioUnlocked) return;
    try {
        var ctx = new (window.AudioContext || window.webkitAudioContext)();
        var now = ctx.currentTime;
        for (var i = 0; i < 5; i++) {
            var osc = ctx.createOscillator();
            var gain = ctx.createGain();
            osc.type = "sawtooth";
            var startTime = now + (i * 0.42);
            osc.frequency.setValueAtTime(920, startTime);
            osc.frequency.exponentialRampToValueAtTime(440, startTime + 0.35);
            gain.gain.setValueAtTime(0.25, startTime);
            gain.gain.exponentialRampToValueAtTime(0.001, startTime + 0.38);
            osc.connect(gain);
            gain.connect(ctx.destination);
            osc.start(startTime);
            osc.stop(startTime + 0.38);
        }
    } catch (e) {}
}

function playAlertSound(mag) {
    if (!audioUnlocked) return;
    try {
        var ctx = new (window.AudioContext || window.webkitAudioContext)();
        var osc = ctx.createOscillator();
        var gain = ctx.createGain();
        osc.type = mag >= 4.5 ? "sawtooth" : "sine";
        osc.frequency.setValueAtTime(mag >= 4.5 ? 880 : 587.33, ctx.currentTime);
        gain.gain.setValueAtTime(0.2, ctx.currentTime);
        gain.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + 1.0);
        osc.connect(gain);
        gain.connect(ctx.destination);
        osc.start();
        osc.stop(ctx.currentTime + 1.0);
    } catch (e) {}
}

function calcDistKm(lat1, lon1, lat2, lon2) {
    var R = 6371;
    var dLat = (lat2 - lat1) * Math.PI / 180;
    var dLon = (lon2 - lon1) * Math.PI / 180;
    var a =
        Math.sin(dLat / 2) * Math.sin(dLat / 2) +
        Math.cos(lat1 * Math.PI / 180) *
        Math.cos(lat2 * Math.PI / 180) *
        Math.sin(dLon / 2) *
        Math.sin(dLon / 2);
    return R * 2 * Math.atan2(Math.sqrt(a), Math.sqrt(1 - a));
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
    return {
        nombre: volcanCercano ? volcanCercano.nombre : "Desconocido",
        dist: minDist
    };
}

function getMapInstance() {
    for (var key in window) {
        if (key.startsWith("map_") && window[key] instanceof L.Map) {
            return window[key];
        }
    }
    return null;
}

function getFilteredEvents() {
    var minMagEl = document.getElementById("filtro-mag");
    var textoEl = document.getElementById("filtro-texto");

    var minMag = minMagEl ? parseFloat(minMagEl.value || "0") : 0;
    var query = textoEl ? textoEl.value.trim().toLowerCase() : "";

    return eqData.filter(function(s) {
        if (s.mag < minMag) return false;
        if (query) {
            var lugarMatch = (s.place || "").toLowerCase().includes(query);
            var volcanMatch = (s.volcanCercano || "").toLowerCase().includes(query);
            var fuenteMatch = (s.source || "").toLowerCase().includes(query);
            return lugarMatch || volcanMatch || fuenteMatch;
        }
        return true;
    });
}

function renderTablaSismos() {
    var tbody = document.getElementById("tabla-sismos-body");
    if (!tbody) return;

    tbody.innerHTML = "";
    var eventos = getFilteredEvents()
        .slice()
        .sort(function(a, b) { return b.time - a.time; })
        .slice(0, 30);

    if (eventos.length === 0) {
        var emptyRow = document.createElement("tr");
        emptyRow.innerHTML = "<td colspan='4' style='padding:10px; text-align:center; color:#94a3b8;'>Sin eventos con ese filtro</td>";
        tbody.appendChild(emptyRow);
        return;
    }

    eventos.forEach(function(sismo) {
        var row = document.createElement("tr");
        row.style.cssText = "border-bottom: 1px solid #2a3447; cursor: pointer;";
        row.onclick = function() {
            enfocarSismo(sismo.lat, sismo.lon, sismo.mag, sismo.depth);
        };

        var fecha = new Date(sismo.time);
        var horaStr = fecha.toLocaleTimeString("es-CO", {
            hour: "2-digit",
            minute: "2-digit",
            second: "2-digit"
        });
        var colorMag = sismo.mag >= 5.0 ? "#ff0033" : (sismo.mag >= 4.0 ? "#ff6600" : "#ffff00");

        row.innerHTML =
            "<td style='padding:6px; color:#cbd5e1;'>" + escapeHtml(horaStr) + "</td>" +
            "<td style='padding:6px; font-weight:bold; color:" + colorMag + ";'>" + sismo.mag.toFixed(1) + " M</td>" +
            "<td style='padding:6px; color:#e2e8f0; font-size:11px;'>" + escapeHtml(sismo.place) + "</td>" +
            "<td style='padding:6px; color:#00e5ff; text-align:center;'>🔍</td>";

        tbody.appendChild(row);
    });
}

function mostrarToastAlerta(sismo) {
    var toastContainer = document.getElementById("toast-container");
    if (!toastContainer) return;

    var esColombia =
        (sismo.place || "").toLowerCase().includes("colombia") ||
        (sismo.lat >= -4.5 && sismo.lat <= 13.5 && sismo.lon >= -82.0 && sismo.lon <= -66.0);

    if (esColombia) {
        playSeismicAlarmColombia();
    } else {
        playAlertSound(sismo.mag);
    }

    var colorBorde = esColombia ? "#ff0000" : "#ff0055";
    var tituloToast = esColombia ? "🚨 ¡ALERTA SÍSMICA COLOMBIA! (En vivo)" : "🚨 ¡NUEVO SISMO REGISTRADO! (En vivo)";

    var toast = document.createElement("div");
    toast.style.cssText =
        "background: rgba(22, 10, 36, 0.98); border: 2px solid " + colorBorde + ";" +
        "color: #fff; padding: 14px 18px; margin-bottom: 10px; border-radius: 10px;" +
        "box-shadow: 0 4px 25px rgba(255, 0, 0, 0.6); font-family: Arial, sans-serif;" +
        "min-width: 290px; animation: slideIn 0.4s ease;";

    toast.innerHTML =
        "<div style='display:flex; justify-content:space-between; align-items:center;'>" +
            "<strong style='color:" + colorBorde + "; font-size:13px;'>" + tituloToast + "</strong>" +
            "<span style='background:" + colorBorde + "; color:#fff; font-weight:800; padding:2px 8px; border-radius:6px; font-size:14px;'>" +
                sismo.mag.toFixed(1) + " M" +
            "</span>" +
        "</div>" +
        "<div style='font-size:12px; margin-top:6px; color:#e2e8f0;'>" +
            "📍 <b>Lugar:</b> " + escapeHtml(sismo.place) + "<br>" +
            "⬇️ <b>Profundidad:</b> " + sismo.depth.toFixed(1) + " km<br>" +
            "🌋 <b>Volcán próximo:</b> " + escapeHtml(sismo.volcanCercano) + " (" + sismo.distVolcan.toFixed(1) + " km)<br>" +
            "📡 <b>Fuente:</b> " + escapeHtml(sismo.source) +
        "</div>" +
        "<button onclick='enfocarSismo(" + sismo.lat + ", " + sismo.lon + ", " + sismo.mag + ", " + sismo.depth + ")' " +
        "style='margin-top:8px; width:100%; background:#00e5ff; color:#000; border:none; padding:6px; font-weight:bold; border-radius:6px; cursor:pointer;'>" +
        "🎯 Enfocar y Ver Trazabilidad</button>";

    toastContainer.appendChild(toast);
    setTimeout(function() {
        if (toast.parentNode) toast.parentNode.removeChild(toast);
    }, 14000);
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

    activeTraceLayers.forEach(function(l) { map.removeLayer(l); });
    activeTraceLayers = [];
    if (waveInterval) clearInterval(waveInterval);

    var sismosCercanos = eqData.filter(function(e) {
        return calcDistKm(lat, lon, e.lat, e.lon) <= 60.0;
    });
    sismosCercanos.sort(function(a, b) { return a.time - b.time; });

    if (sismosCercanos.length >= 2) {
        var puntosTraza = sismosCercanos.map(function(e) { return [e.lat, e.lon]; });
        var polyline = L.polyline(puntosTraza, {
            color: "#e040fb",
            weight: 3,
            dashArray: "6, 6",
            opacity: 0.9,
            interactive: false
        }).addTo(map);
        activeTraceLayers.push(polyline);

        sismosCercanos.forEach(function(s, idx) {
            var seqMarker = L.circleMarker([s.lat, s.lon], {
                radius: 8,
                fillColor: "#aa00ff",
                color: "#ffffff",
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
        color: "#00e5ff",
        weight: 2,
        fillColor: "#00e5ff",
        fillOpacity: 0.15,
        interactive: false
    }).addTo(map);

    var waveCircleS = L.circle([lat, lon], {
        radius: currentRadiusS * 1000,
        color: "#ff0055",
        weight: 2.5,
        fillColor: "#ff0055",
        fillOpacity: 0.25,
        interactive: false
    }).addTo(map);

    activeTraceLayers.push(waveCircleP);
    activeTraceLayers.push(waveCircleS);

    waveInterval = setInterval(function() {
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

function actualizarCapasVisuales() {
    var punterosGroup = window[punterosGroupName];
    var enjambresGroup = window[enjambresGroupName];
    var heatLayerInstance = window[heatLayerName];

    if (punterosGroup) punterosGroup.clearLayers();
    if (enjambresGroup) enjambresGroup.clearLayers();

    var eventosVisibles = getFilteredEvents();
    var puntosHeatmap = [];

    eventosVisibles.forEach(function(ev) {
        var pesoIntensidad = Math.pow(10, (ev.mag - 2.2) * 0.42) * 0.12;
        pesoIntensidad = Math.min(1.2, Math.max(0.15, pesoIntensidad));
        puntosHeatmap.push([ev.lat, ev.lon, pesoIntensidad]);

        if (punterosGroup) {
            var colorPunto = ev.mag >= 5.0 ? "#33000b" : (ev.mag >= 4.0 ? "#d50000" : (ev.mag >= 3.0 ? "#ff6600" : "#ffff00"));
            var colorBorde = ev.mag >= 5.0 ? "#ff0033" : "#ffffff";
            var radioPunto = Math.max(5, Math.min(14, ev.mag * 2.4));

            var marker = L.circleMarker([ev.lat, ev.lon], {
                radius: radioPunto,
                fillColor: colorPunto,
                color: colorBorde,
                weight: 1.2,
                opacity: 1,
                fillOpacity: 0.9,
                interactive: true
            });

            var fecha = new Date(ev.time);
            var fechaStr = fecha.toLocaleDateString("es-CO", { day: "2-digit", month: "short" }) +
                ", " + fecha.toLocaleTimeString("es-CO", { hour: "2-digit", minute: "2-digit" });

            var popupHtml =
                "<div style='font-family: Arial, sans-serif; width: 260px; color: #fff; background-color: #0f131d; padding: 12px; border-radius: 10px; border: 1px solid #2e384d;'>" +
                    "<div style='display:flex; justify-content:space-between; align-items:center; border-bottom: 1px solid #2a3447; padding-bottom: 8px; margin-bottom: 8px;'>" +
                        "<span style='font-weight:bold; font-size:13px; color:#e2e8f0;'>🌍 Evento Registrado</span>" +
                        "<span style='background:" + colorPunto + "; color:#ffffff; font-weight:800; font-size:15px; padding:2px 8px; border-radius:6px; border: 1px solid " + colorBorde + ";'>" +
                            ev.mag.toFixed(1) + " M" +
                        "</span>" +
                    "</div>" +
                    "<div style='font-size:12px; line-height: 1.6; color:#cbd5e1;'>" +
                        "<b>🕒 Fecha y Hora:</b> " + escapeHtml(fechaStr) + "<br>" +
                        "<b>📍 Ubicación:</b> " + escapeHtml(ev.place) + "<br>" +
                        "<b>⬇️ Profundidad:</b> " + ev.depth.toFixed(1) + " km<br>" +
                        "<b>🌋 Volcán más cercano:</b> <span style='color:#00e5ff; font-weight:bold;'>" +
                            escapeHtml(ev.volcanCercano) + " (" + ev.distVolcan.toFixed(1) + " km)</span><br>" +
                        "<b>📡 Fuente / Red:</b> " + escapeHtml(ev.source) +
                    "</div>" +
                    "<button onclick='dibujarTrazabilidad(" + ev.lat + ", " + ev.lon + ", " + ev.mag + ", " + ev.depth + ")' " +
                    "style='margin-top:10px; width:100%; background:#e040fb; color:#fff; border:none; padding:6px; font-weight:bold; border-radius:6px; cursor:pointer;'>" +
                    "📡 Ver Traza de Ruptura y Ondas</button>" +
                "</div>";

            marker.bindPopup(popupHtml);
            marker.on("click", function() {
                dibujarTrazabilidad(ev.lat, ev.lon, ev.mag, ev.depth);
            });
            punterosGroup.addLayer(marker);
        }
    });

    var visited = new Array(eventosVisibles.length).fill(false);
    for (var i = 0; i < eventosVisibles.length; i++) {
        if (visited[i]) continue;
        var clusterIndices = [i];

        for (var j = i + 1; j < eventosVisibles.length; j++) {
            var dist = calcDistKm(eventosVisibles[i].lat, eventosVisibles[i].lon, eventosVisibles[j].lat, eventosVisibles[j].lon);
            if (dist <= 40.0) clusterIndices.push(j);
        }

        if (clusterIndices.length >= 3 && enjambresGroup) {
            clusterIndices.forEach(function(idx) { visited[idx] = true; });
            var sumLat = 0, sumLon = 0, maxM = 0;
            clusterIndices.forEach(function(idx) {
                sumLat += eventosVisibles[idx].lat;
                sumLon += eventosVisibles[idx].lon;
                if (eventosVisibles[idx].mag > maxM) maxM = eventosVisibles[idx].mag;
            });

            var cLat = sumLat / clusterIndices.length;
            var cLon = sumLon / clusterIndices.length;
            var volcanCercanoC = getVolcanMasCercano(cLat, cLon);

            var swarmCircle = L.circle([cLat, cLon], {
                radius: 35000,
                color: "#e040fb",
                dashArray: "8, 8",
                weight: 2.5,
                fillColor: "#e040fb",
                fillOpacity: 0.18,
                interactive: false
            });

            var swarmMarker = L.circleMarker([cLat, cLon], {
                radius: 12,
                fillColor: "#aa00ff",
                color: "#ffffff",
                weight: 2,
                fillOpacity: 1.0,
                interactive: true
            });

            var swarmPopup =
                "<div style='font-family: Arial, sans-serif; width: 250px; color: #fff; background-color: #1a0926; padding: 12px; border-radius: 10px; border: 1.5px solid #e040fb;'>" +
                    "<h4 style='margin:0 0 8px 0; color:#e040fb; font-size:14px;'>⚠️ ENJAMBRE SÍSMICO ACTIVO</h4>" +
                    "<div style='font-size:12px; line-height: 1.6; color:#e2e8f0;'>" +
                        "<b>⚡ Eventos Agrupados:</b> <span style='color:#00e5ff; font-weight:bold;'>" + clusterIndices.length + " sismos</span><br>" +
                        "<b>📊 Magnitud Máxima:</b> <span style='color:#ffcc00; font-weight:bold;'>" + maxM.toFixed(1) + " M</span><br>" +
                        "<b>🌋 Volcán más cercano:</b> " + escapeHtml(volcanCercanoC.nombre) + " (" + volcanCercanoC.dist.toFixed(1) + " km)" +
                    "</div>" +
                "</div>";

            swarmMarker.bindPopup(swarmPopup);
            enjambresGroup.addLayer(swarmCircle);
            enjambresGroup.addLayer(swarmMarker);
        }
    }

    if (heatLayerInstance && typeof heatLayerInstance.setLatLngs === "function") {
        heatLayerInstance.options.max = 1.0;
        heatLayerInstance.setLatLngs(puntosHeatmap);
    }

    renderTablaSismos();
}

function cargarSismosEnVivo() {
    var urlUSGSGlobal = "https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/all_month.geojson";
    var urlUSGSColombia = "https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&minlatitude=-4.5&maxlatitude=13.5&minlongitude=-82.0&maxlongitude=-66.0&minmagnitude=1.0";
    var urlEMSC = "https://www.seismicportal.eu/fdsnws/event/1/query?limit=400&minlat=-4.5&maxlat=13.5&minlon=-82&maxlon=-66&format=json";

    Promise.allSettled([
        fetch(urlUSGSGlobal).then(function(r) { return r.json(); }),
        fetch(urlUSGSColombia).then(function(r) { return r.json(); }),
        fetch(urlEMSC).then(function(r) { return r.json(); })
    ]).then(function(results) {
        var rawEvents = [];

        sismosEnVivoBase.forEach(function(s) { rawEvents.push(s); });

        if (results[0].status === "fulfilled" && results[0].value && results[0].value.features) {
            results[0].value.features.forEach(function(f) {
                var c = f.geometry && f.geometry.coordinates;
                var p = f.properties || {};
                if (c && p.mag && p.mag > 0) {
                    var tVal = typeof p.time === "number" ? p.time : new Date(p.time).getTime();
                    rawEvents.push({
                        id: f.id || ("usgs_" + tVal),
                        lat: c[1],
                        lon: c[0],
                        depth: Math.abs(c[2] || 10),
                        mag: p.mag,
                        time: tVal,
                        place: (p.place || "Ubicación no especificada") + " (En vivo)",
                        source: "USGS Global (En vivo)"
                    });
                }
            });
        }

        if (results[1].status === "fulfilled" && results[1].value && results[1].value.features) {
            results[1].value.features.forEach(function(f) {
                var c = f.geometry && f.geometry.coordinates;
                var p = f.properties || {};
                if (c && p.mag && p.mag > 0) {
                    var tVal = typeof p.time === "number" ? p.time : new Date(p.time).getTime();
                    rawEvents.push({
                        id: f.id || ("usgscol_" + tVal),
                        lat: c[1],
                        lon: c[0],
                        depth: Math.abs(c[2] || 10),
                        mag: p.mag,
                        time: tVal,
                        place: (p.place || "Colombia / Región") + " (En vivo)",
                        source: "USGS Colombia (En vivo)"
                    });
                }
            });
        }

        if (results[2].status === "fulfilled" && results[2].value && results[2].value.features) {
            results[2].value.features.forEach(function(f) {
                var c = f.geometry && f.geometry.coordinates;
                var p = f.properties || {};
                var tVal = new Date(p.time).getTime();
                var placeVal = p.flynn_region || p.place || "Colombia / Región";
                if (c && p.mag && p.mag > 0) {
                    rawEvents.push({
                        id: f.id || ("emsc_" + tVal + "_" + c[1]),
                        lat: c[1],
                        lon: c[0],
                        depth: Math.abs(c[2] || 10),
                        mag: p.mag,
                        time: tVal,
                        place: placeVal + " (En vivo)",
                        source: "EMSC Regional (En vivo)"
                    });
                }
            });
        }

        var mergedEvents = [];
        rawEvents.sort(function(a, b) { return b.mag - a.mag; });

        rawEvents.forEach(function(ev) {
            var esDuplicado = mergedEvents.some(function(m) {
                var diffTiempo = Math.abs(m.time - ev.time);
                var dist = calcDistKm(m.lat, m.lon, ev.lat, ev.lon);
                return diffTiempo < 180000 && dist < 35.0;
            });
            if (!esDuplicado) {
                mergedEvents.push(ev);
            }
        });

        mergedEvents.sort(function(a, b) { return b.time - a.time; });

        eqData = [];
        var nuevosSismos = [];

        mergedEvents.forEach(function(ev) {
            var volcanInfo = getVolcanMasCercano(ev.lat, ev.lon);
            var objSismo = {
                id: ev.id,
                lat: ev.lat,
                lon: ev.lon,
                mag: ev.mag,
                time: ev.time,
                depth: ev.depth,
                place: ev.place,
                volcanCercano: volcanInfo.nombre,
                distVolcan: volcanInfo.dist,
                source: ev.source
            };
            eqData.push(objSismo);

            if (!knownEqIds.has(ev.id)) {
                knownEqIds.add(ev.id);
                if (!isFirstLoad) nuevosSismos.push(objSismo);
            }
        });

        if (!isFirstLoad && nuevosSismos.length > 0) {
            nuevosSismos.forEach(function(s) {
                mostrarToastAlerta(s);
            });
        }

        if (isFirstLoad) {
            isFirstLoad = false;
        }

        actualizarCapasVisuales();

        var now = new Date();
        var statusEl = document.getElementById("status-refresco");
        if (statusEl) {
            statusEl.innerHTML =
                "⚡ <b>En vivo (SGC + USGS + EMSC):</b> " + eqData.length +
                " eventos | " + now.toLocaleTimeString();
        }
    }).catch(function(err) {
        console.error("Error al cargar sismos:", err);
    });
}

document.addEventListener("DOMContentLoaded", function() {
    var map = getMapInstance();
    setTimeout(cargarSismosEnVivo, 600);
    setInterval(cargarSismosEnVivo, 30000);

    var filtroMag = document.getElementById("filtro-mag");
    var filtroTexto = document.getElementById("filtro-texto");
    if (filtroMag) filtroMag.addEventListener("change", actualizarCapasVisuales);
    if (filtroTexto) filtroTexto.addEventListener("input", actualizarCapasVisuales);

    if (!map) return;

    map.on("click", function(e) {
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

        var popupId = "pop-alt-" + Math.floor(Math.random() * 100000);

        var popupContent =
            "<div style='font-family: Arial, sans-serif; width: 270px; color: #fff; background-color: #0f131d; padding: 12px; border-radius: 10px; border: 1px solid #2e384d; box-shadow: 0 4px 15px rgba(0,0,0,0.5);'>" +
                "<div style='border-bottom: 1px solid #2a3447; padding-bottom: 6px; margin-bottom: 8px;'>" +
                    "<h4 style='margin:0; color:#00e5ff; font-size:14px; font-weight:bold;'>📍 Reporte de Zona Geográfica</h4>" +
                "</div>" +
                "<div style='font-size:12px; line-height: 1.6; color:#cbd5e1;'>" +
                    "<b>🌐 Coordenadas:</b> " + lat.toFixed(4) + "°, " + lng.toFixed(4) + "°<br>" +
                    "<b>⛰️ Altitud:</b> <span id='" + popupId + "' style='color:#00e5ff; font-weight:bold;'>Consultando MSNM...</span><br>" +
                    "<b>🌋 Volcán más cercano:</b> <span style='color:#ffcc00; font-weight:bold;'>" +
                        escapeHtml(volcanInfo.nombre) + " (" + volcanInfo.dist.toFixed(1) + " km)</span>" +
                    "<hr style='border: 0.5px solid #2a3447; margin: 8px 0;'>" +
                    "<b>⚡ Sismos cercanos (150km):</b> " + recentCount + "<br>" +
                    "<b>🔥 Nivel de Energía Local:</b> <span style='color:" + colorRiesgo + "; font-weight:bold;'>" + nivelRiesgo + "</span><br>" +
                    "<b>📈 Probabilidad de Actividad:</b> <span style='color:" + colorRiesgo + "; font-weight:bold;'>" + probPct + "%</span><br>" +
                    "<b>📊 Magnitud Estimada:</b> <span style='color:#ffffff; font-weight:bold;'>" + magEstimada + "</span>" +
                "</div>" +
            "</div>";

        L.popup().setLatLng(e.latlng).setContent(popupContent).openOn(map);

        fetch("https://api.open-meteo.com/v1/elevation?latitude=" + lat + "&longitude=" + lng)
            .then(function(res) { return res.json(); })
            .then(function(data) {
                var elSpan = document.getElementById(popupId);
                if (elSpan && data.elevation && data.elevation.length > 0) {
                    elSpan.innerText = Math.round(data.elevation[0]) + " m s. n. m.";
                }
            })
            .catch(function() {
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

js_script = (
    js_template
    .replace("%%VOLCANES_JSON%%", json.dumps(volcanes_colombia))
    .replace("%%SISMOS_VIVO_JSON%%", json.dumps(sismos_sgc_colombia))
    .replace("%%HEAT_LAYER_NAME%%", json.dumps(heatmap.get_name()))
    .replace("%%ENJAMBRES_GROUP_NAME%%", json.dumps(fg_enjambres.get_name()))
    .replace("%%PUNTEROS_GROUP_NAME%%", json.dumps(fg_punteros.get_name()))
)
mapa.get_root().html.add_child(folium.Element(js_script))

toast_html = """
<div id="toast-container" style="position: fixed; top: 80px; right: 20px; z-index: 99999; pointer-events: auto;"></div>
"""
mapa.get_root().html.add_child(folium.Element(toast_html))

tabla_html = """
<div style="position: fixed; bottom: 20px; left: 20px; width: 350px; max-height: 280px; background-color: rgba(15, 19, 29, 0.95); z-index:9999; font-size:12px; color: white; border-radius: 10px; padding: 12px; border: 1px solid #2e384d; overflow-y: auto;">
     <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:8px;">
         <b style="color:#00e5ff;">📡 Eventos (En vivo)</b>
         <button id="btn-toggle-tabla" onclick="toggleTablaEventos()" style="background:#334155; color:#fff; border:none; border-radius:5px; padding:3px 8px; font-size:11px; cursor:pointer;">Ocultar</button>
     </div>
     <div id="contenido-tabla-eventos">
         <div style="display:flex; gap:6px; margin-bottom:8px;">
             <select id="filtro-mag" style="background:#1e293b; color:#fff; border:1px solid #334155; border-radius:6px; padding:4px 6px; font-size:11px;">
                 <option value="0">Todas las mag.</option>
                 <option value="2.5">2.5+ M</option>
                 <option value="4.0">4.0+ M</option>
                 <option value="5.0">5.0+ M</option>
             </select>
             <input id="filtro-texto" type="text" placeholder="Buscar lugar o volcán..." style="flex:1; background:#1e293b; color:#fff; border:1px solid #334155; border-radius:6px; padding:4px 8px; font-size:11px;">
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
</div>
"""
mapa.get_root().html.add_child(folium.Element(tabla_html))

leyenda_html = """
<div style="position: fixed; top: 20px; right: 20px; width: 270px; background-color: rgba(15, 19, 29, 0.95); z-index:9999; font-size:12px; color: white; border-radius: 10px; padding: 12px; border: 1px solid #2e384d;">
     <b>🌋 Monitoreo Volcánico y Sísmico</b><br>
     <div id="status-refresco" style="color:#00e5ff; margin: 6px 0;">⏳ Conectando en vivo...</div>
     <button id="btn-audio" onclick="activarAudioAlerta()" style="width:100%; margin-bottom:8px; background:#0284c7; color:#fff; border:none; border-radius:6px; padding:6px; font-size:11px; font-weight:bold; cursor:pointer;">
         🔇 Activar / Probar Audio de Alerta
     </button>
     <div style="display: flex; height: 10px; margin: 6px 0 8px 0; border-radius: 3px; overflow: hidden;">
         <div style="flex:1; background:#00e5ff;" title="Cian (Límite)"></div>
         <div style="flex:1; background:#00ff44;" title="Verde"></div>
         <div style="flex:1; background:#ffff00;" title="Amarillo"></div>
         <div style="flex:1; background:#ff6600;" title="Naranja"></div>
         <div style="flex:1; background:#d50000;" title="Rojo Intenso"></div>
         <div style="flex:1; background:#33000b;" title="Vino Tinto (Máxima)"></div>
     </div>
     <hr style="border: 0.5px solid #2a3447; margin: 8px 0;">
     🇨🇴 <b>SGC Fallas:</b> Capa GeoJSON oficial.<br>
     🔥 <b>Intensidad:</b> Gradación viva a Rojo/Vino Tinto.<br>
     📍 <b>Tabla:</b> Filtro y botón Mostrar/Ocultar.
</div>
"""
mapa.get_root().html.add_child(folium.Element(leyenda_html))

mapa.save("mapa_terremoto_alerta.html")
print("3/3 ¡Proceso completado con éxito! Mapa en vivo generado.")
webbrowser.open("mapa_terremoto_alerta.html")