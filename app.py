import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Weather App | Jishnu Kumar",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
    #MainMenu, footer, header { visibility: hidden; }
    .stApp { background: #020817; }
    .block-container {
        padding: 0 !important;
        margin: 0 !important;
        max-width: 100% !important;
    }
    iframe { border: none !important; }
</style>
""", unsafe_allow_html=True)


html = r"""
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1">

<link rel="stylesheet"
href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css">

<style>
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

html, body {
    width: 100%;
    height: 100%;
    overflow: hidden;
    background: #020817;
    color: white;
    font-family: Arial, sans-serif;
}

#app {
    position: relative;
    width: 100%;
    height: 100vh;
    min-height: 600px;
    overflow: hidden;
    background: radial-gradient(ellipse at center, #12365b, #07182f 45%, #020817);
}

/* STARS */

.stars {
    position: absolute;
    inset: 0;
    z-index: 0;
    pointer-events: none;
    background-image:
        radial-gradient(2px 2px at 20px 30px, white, transparent),
        radial-gradient(2px 2px at 100px 150px, white, transparent),
        radial-gradient(1px 1px at 200px 80px, white, transparent),
        radial-gradient(2px 2px at 300px 250px, white, transparent),
        radial-gradient(1px 1px at 450px 100px, white, transparent),
        radial-gradient(2px 2px at 600px 350px, white, transparent);
    background-size: 650px 450px;
    opacity: 0.5;
}

/* EARTH */

#globe-container {
    position: absolute;
    inset: 0;
    z-index: 1;
    display: flex;
    align-items: center;
    justify-content: center;
    transition: opacity 1s ease;
}

#globe {
    width: min(115vw, 1150px);
    height: min(115vw, 1150px);
    max-height: 115vh;
}

/* INTRO */

#intro {
    position: absolute;
    inset: 0;
    z-index: 100;
    background: rgba(2, 8, 23, 0.35);
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    text-align: center;
    backdrop-filter: blur(2px);
    transition: opacity 1s ease, visibility 1s ease;
}

#intro.hide {
    opacity: 0;
    visibility: hidden;
    pointer-events: none;
}

.intro-earth {
    font-size: 110px;
    animation: rotateEarth 8s linear infinite;
    filter: drop-shadow(0 0 35px #159cff);
}

@keyframes rotateEarth {
    to { transform: rotate(360deg); }
}

.intro-title {
    font-size: clamp(25px, 5vw, 55px);
    letter-spacing: 5px;
    margin-top: 25px;
    text-shadow: 0 0 25px #168be4;
    animation: appear 1.2s ease;
}

.intro-subtitle {
    margin-top: 20px;
    letter-spacing: 4px;
    color: #61c5ff;
    font-size: 15px;
}

.intro-loading {
    width: 180px;
    height: 3px;
    margin-top: 40px;
    background: #173958;
    overflow: hidden;
}

.intro-loading::after {
    content: "";
    display: block;
    width: 40%;
    height: 100%;
    background: #36baff;
    animation: loading 2s ease-in-out infinite;
}

@keyframes loading {
    from { transform: translateX(-100%); }
    to { transform: translateX(300%); }
}

@keyframes appear {
    from { opacity: 0; transform: translateY(30px); }
    to { opacity: 1; transform: translateY(0); }
}

/* HEADER */

.header {
    position: absolute;
    z-index: 30;
    top: 25px;
    left: 0;
    width: 100%;
    text-align: center;
    pointer-events: none;
}

.header h1 {
    font-size: clamp(20px, 3vw, 32px);
    letter-spacing: 5px;
    text-shadow: 0 0 20px #259eff;
}

.header p {
    color: #8fcfff;
    font-size: 12px;
    letter-spacing: 3px;
    margin-top: 8px;
}

/* SEARCH */

.search-area {
    position: absolute;
    z-index: 35;
    top: 125px;
    left: 50%;
    transform: translateX(-50%);
    width: min(650px, 90%);
}

.search-box {
    display: flex;
    align-items: center;
    padding: 8px;
    border-radius: 50px;
    background: rgba(8, 28, 52, 0.9);
    border: 1px solid rgba(76, 184, 255, 0.8);
    box-shadow: 0 0 35px rgba(0, 149, 255, 0.25);
    backdrop-filter: blur(15px);
    transition: 0.3s;
}

.search-box:focus-within {
    box-shadow: 0 0 45px rgba(0, 175, 255, 0.6);
    transform: scale(1.02);
}

.search-box input {
    flex: 1;
    min-width: 0;
    border: none;
    outline: none;
    background: transparent;
    color: white;
    padding: 15px 20px;
    font-size: 18px;
}

.search-box input::placeholder {
    color: #9abbd6;
}

.search-box button {
    border: none;
    background: linear-gradient(120deg, #168be4, #36c4ff);
    color: white;
    border-radius: 50px;
    padding: 14px 25px;
    font-size: 15px;
    font-weight: bold;
    cursor: pointer;
    transition: 0.3s;
}

.search-box button:hover {
    transform: scale(1.06);
    box-shadow: 0 0 20px #168be4;
}

#message {
    text-align: center;
    color: #a9ddff;
    margin-top: 12px;
    font-size: 13px;
    text-shadow: 0 0 10px black;
}

/* MAP CONTAINER */

#map-panel {
    position: absolute;
    inset: 0;
    z-index: 2;
    display: none;
    overflow: hidden;
    background: #07182f;
    animation: mapReveal 1.2s ease;
}

@keyframes mapReveal {
    from {
        opacity: 0;
        transform: scale(1.12);
        filter: blur(12px);
    }
    to {
        opacity: 1;
        transform: scale(1);
        filter: blur(0);
    }
}

#map {
    position: absolute;
    inset: 0;
    z-index: 1;
    width: 100%;
    height: 100%;
}

/* MAP TINT - INSIDE MAP PANEL */

#map-tint {
    position: absolute;
    inset: 0;
    z-index: 2;
    pointer-events: none;
    opacity: 0;
    transition: opacity 1s ease;
}

#map-tint.rain {
    background: rgba(0, 15, 45, 0.25);
    opacity: 1;
}

#map-tint.snow {
    background: rgba(170, 205, 235, 0.12);
    opacity: 1;
}

#map-tint.cloudy {
    background: rgba(15, 25, 45, 0.22);
    opacity: 1;
}

#map-tint.storm {
    background: rgba(0, 0, 20, 0.35);
    opacity: 1;
}

#map-tint.sunny {
    background: rgba(255, 180, 60, 0.05);
    opacity: 1;
}

/* WEATHER ANIMATION LAYER */

#effects {
    position: absolute;
    inset: 0;
    z-index: 3;
    pointer-events: none;
    overflow: hidden;
    background: transparent;
}

/* LOCATION TITLE */

.map-location-label {
    position: absolute;
    top: 190px;
    left: 50%;
    transform: translateX(-50%);
    z-index: 30;
    text-align: center;
    padding: 12px 25px;
    border-radius: 15px;
    background: rgba(3, 20, 40, 0.85);
    border: 1px solid rgba(0, 220, 255, 0.6);
    box-shadow: 0 0 25px rgba(0, 200, 255, 0.3);
    backdrop-filter: blur(15px);
    animation: labelAppear 1s ease;
}

@keyframes labelAppear {
    from { opacity: 0; transform: translate(-50%, -25px); }
    to { opacity: 1; transform: translate(-50%, 0); }
}

/* WEATHER PANEL */

#weather-panel {
    position: absolute;
    z-index: 25;
    top: 50%;
    left: 50%;
    transform: translate(-50%, -50%);
    width: min(390px, 88%);
    padding: 30px;
    border: 1px solid rgba(130, 210, 255, 0.55);
    background: rgba(3, 20, 40, 0.82);
    border-radius: 25px;
    backdrop-filter: blur(20px);
    display: none;
    text-align: center;
    box-shadow: 0 0 40px rgba(0, 130, 255, 0.25);
    animation: weatherAppear 0.8s ease forwards;
}

@keyframes weatherAppear {
    from {
        opacity: 0;
        transform: translate(-50%, -35%) scale(0.8);
    }
    to {
        opacity: 1;
        transform: translate(-50%, -50%) scale(1);
    }
}

#weather-icon {
    font-size: 65px;
    animation: iconFloat 3s ease-in-out infinite;
}

@keyframes iconFloat {
    0%, 100% { transform: translateY(0); }
    50% { transform: translateY(-10px); }
}

#temperature {
    font-size: 65px;
    font-weight: bold;
    margin-top: 8px;
    text-shadow: 0 0 25px #36baff;
}

#weather-description {
    color: #8fd4ff;
    font-size: 19px;
    margin-top: 8px;
}

#city-location {
    color: #d2eaff;
    font-size: 14px;
    margin-top: 15px;
}

.weather-divider {
    width: 75%;
    height: 1px;
    margin: 20px auto;
    background: rgba(120, 200, 255, 0.35);
}

#weather-details {
    font-size: 14px;
    color: #d2eaff;
    line-height: 2.2;
}

/* RAIN */

.raindrop {
    position: absolute;
    top: -100px;
    width: 2px;
    height: var(--length, 45px);
    border-radius: 5px;
    background: linear-gradient(
        to bottom,
        transparent,
        rgba(190, 225, 255, 0.95),
        white
    );
    opacity: var(--opacity, 0.7);
    filter: blur(0.2px);
    animation: realisticRain var(--speed, 0.8s) linear infinite;
}

@keyframes realisticRain {
    to { transform: translate(-100px, 115vh); }
}

.rain-mist {
    position: absolute;
    inset: 0;
    background: linear-gradient(
        to bottom,
        transparent 20%,
        rgba(130, 180, 220, 0.12),
        transparent
    );
    animation: mistMovement 8s ease-in-out infinite alternate;
}

@keyframes mistMovement {
    from { opacity: 0.3; transform: translateX(-2%); }
    to { opacity: 0.9; transform: translateX(2%); }
}

/* SNOW */

.snowflake {
    position: absolute;
    top: -20px;
    width: var(--size, 4px);
    height: var(--size, 4px);
    border-radius: 50%;
    background: white;
    box-shadow: 0 0 8px white, 0 0 15px #a8d9ff;
    animation: realisticSnow var(--speed, 10s) linear infinite;
}

@keyframes realisticSnow {
    0% { transform: translate(0, -20px); }
    50% { transform: translate(var(--drift, 40px), 50vh); }
    100% {
        transform: translate(calc(var(--drift, 40px) * -0.5), 115vh);
    }
}

/* CLOUDS */

.cloud {
    position: absolute;
    width: var(--cloud-width, 300px);
    height: var(--cloud-height, 100px);
    border-radius: 50%;
    background:
        radial-gradient(ellipse at 25% 60%, rgba(220,235,250,0.65), transparent 65%),
        radial-gradient(ellipse at 60% 35%, rgba(210,225,245,0.55), transparent 65%),
        radial-gradient(ellipse at 85% 65%, rgba(190,215,240,0.5), transparent 65%);
    filter: blur(9px);
    opacity: var(--cloud-opacity, 0.65);
    animation: cloudMovement var(--duration, 55s) linear infinite;
}

@keyframes cloudMovement {
    from { transform: translateX(-450px); }
    to { transform: translateX(120vw); }
}

/* SUNNY WEATHER */

.sunlight {
    position: absolute;
    width: 550px;
    height: 550px;
    right: -120px;
    top: -130px;
    border-radius: 50%;
    background: radial-gradient(
        circle,
        rgba(255, 220, 100, 0.45),
        rgba(255, 180, 70, 0.18) 45%,
        transparent 72%
    );
    filter: blur(8px);
    animation: sunlightPulse 5s ease-in-out infinite alternate;
}

.sun-rays {
    position: absolute;
    width: 700px;
    height: 700px;
    right: -200px;
    top: -200px;
    border-radius: 50%;
    background: repeating-conic-gradient(
        from 0deg,
        transparent 0deg 18deg,
        rgba(255, 210, 120, 0.12) 19deg 23deg,
        transparent 24deg 45deg
    );
    filter: blur(12px);
    animation: rayRotation 45s linear infinite;
}

@keyframes sunlightPulse {
    from { transform: scale(0.9); opacity: 0.55; }
    to { transform: scale(1.15); opacity: 1; }
}

@keyframes rayRotation {
    to { transform: rotate(360deg); }
}

/* STORM */

.storm-darkness {
    position: absolute;
    inset: 0;
    background: rgba(0, 5, 20, 0.3);
}

.lightning {
    position: absolute;
    inset: 0;
    background: rgba(220, 235, 255, 0.8);
    opacity: 0;
    animation: lightningFlash 7s infinite;
}

@keyframes lightningFlash {
    0%, 89%, 91%, 94%, 100% { opacity: 0; }
    90% { opacity: 0.4; }
    92% { opacity: 0.1; }
    93% { opacity: 0.5; }
}

/* CITY MARKER */

.city-marker {
    width: 18px;
    height: 18px;
    background: #ff3939;
    border: 3px solid white;
    border-radius: 50%;
    box-shadow: 0 0 15px #ff3030;
    position: relative;
}

.city-marker::after {
    content: "";
    position: absolute;
    width: 35px;
    height: 35px;
    left: -11px;
    top: -11px;
    border: 2px solid #ff4545;
    border-radius: 50%;
    animation: markerPulse 1.5s infinite;
}

@keyframes markerPulse {
    from { transform: scale(0.5); opacity: 1; }
    to { transform: scale(1.8); opacity: 0; }
}

/* BACK BUTTON */

#back-button {
    position: absolute;
    z-index: 40;
    bottom: 25px;
    left: 50%;
    transform: translateX(-50%);
    display: none;
    padding: 12px 25px;
    border: 1px solid rgba(120, 200, 255, 0.7);
    border-radius: 30px;
    background: rgba(3, 20, 40, 0.85);
    color: white;
    cursor: pointer;
    font-size: 13px;
    backdrop-filter: blur(10px);
}

#back-button:hover {
    background: #168be4;
}

/* MOBILE */

@media(max-width: 700px) {
    .search-area { top: 110px; }

    #weather-panel {
        width: 85%;
        padding: 22px;
    }

    #weather-icon { font-size: 50px; }
    #temperature { font-size: 50px; }
    #weather-details { font-size: 12px; }

    .search-box input {
        font-size: 14px;
        padding: 12px;
    }

    .search-box button { padding: 12px; }

    .header { top: 20px; }
    .header h1 { letter-spacing: 3px; }

    .map-location-label {
        top: 175px;
        width: 85%;
    }
}
</style>
</head>

<body>

<div id="app">

    <div class="stars"></div>

    <div id="globe-container">
        <div id="globe"></div>
    </div>

    <!-- MAP AND WEATHER EFFECTS ARE NOW TOGETHER -->

    <div id="map-panel">
        <div id="map"></div>
        <div id="map-tint"></div>
        <div id="effects"></div>
    </div>

    <!-- INTRO -->

    <div id="intro">
        <div class="intro-earth">🌍</div>
        <h1 class="intro-title">WELCOME TO WEATHER APP</h1>
        <p class="intro-subtitle">CREATED BY JISHNU KUMAR</p>
        <div class="intro-loading"></div>
    </div>

    <!-- HEADER -->

    <div class="header">
        <h1>WEATHER WORLD</h1>
        <p>EXPLORE THE WORLD • DISCOVER THE WEATHER</p>
    </div>

    <!-- SEARCH -->

    <div class="search-area">
        <div class="search-box">
            <input
                id="city-input"
                type="text"
                placeholder="Search any city or state... e.g. Patna, Karnataka"
                autocomplete="off"
            >
            <button onclick="searchWeather()">SEARCH ↗</button>
        </div>
        <div id="message">🌍 Search a city to explore its weather</div>
    </div>

    <!-- LOCATION TITLE -->

    <div id="map-location-label"
         class="map-location-label"
         style="display:none;">

        <h2 id="map-city-name">CITY</h2>

        <p id="map-state-name"
           style="color:#61c5ff; margin-top:6px;">
            STATE, INDIA
        </p>

    </div>

    <!-- WEATHER PANEL -->

    <div id="weather-panel">
        <div id="weather-icon">🌍</div>
        <div id="temperature">--°C</div>
        <div id="weather-description">Weather information</div>
        <div id="city-location"></div>
        <div class="weather-divider"></div>
        <div id="weather-details"></div>
    </div>

    <button id="back-button" onclick="backToEarth()">
        🌍 BACK TO EARTH
    </button>

</div>

<script src="https://unpkg.com/three"></script>
<script src="https://unpkg.com/globe.gl"></script>
<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>

<script>

// ----------------------------------
// INTRO
// ----------------------------------

window.addEventListener("load", () => {
    setTimeout(() => {
        document.getElementById("intro").classList.add("hide");
    }, 2000);
});


// ----------------------------------
// EARTH
// ----------------------------------

const globeElement = document.getElementById("globe");

const globe = Globe()(globeElement)
    .globeImageUrl(
        "https://unpkg.com/three-globe/example/img/earth-blue-marble.jpg"
    )
    .bumpImageUrl(
        "https://unpkg.com/three-globe/example/img/earth-topology.png"
    )
    .backgroundColor("rgba(0,0,0,0)")
    .showAtmosphere(true)
    .atmosphereColor("#3aafff")
    .atmosphereAltitude(0.16)
    .width(window.innerWidth)
    .height(window.innerHeight);

globe.pointOfView({
    lat: 22.5,
    lng: 82.0,
    altitude: 2.1
}, 0);

globe.controls().autoRotate = true;
globe.controls().autoRotateSpeed = 0.25;


// ----------------------------------
// RESIZE
// ----------------------------------

let map = null;
let mapMarker = null;
let stateLayer = null;

window.addEventListener("resize", () => {
    globe.width(window.innerWidth);
    globe.height(window.innerHeight);

    if (map) {
        map.invalidateSize();
    }
});


// ----------------------------------
// INDIAN STATE CENTERS
// ----------------------------------

const stateCenters = {
    "andhrapradesh": [15.9129, 79.7400],
    "arunachalpradesh": [28.2180, 94.7278],
    "assam": [26.2006, 92.9376],
    "bihar": [25.0961, 85.3131],
    "chhattisgarh": [21.2787, 81.8661],
    "goa": [15.2993, 74.1240],
    "gujarat": [22.2587, 71.1924],
    "haryana": [29.0588, 76.0856],
    "himachalpradesh": [31.1048, 77.1734],
    "jharkhand": [23.6102, 85.2799],
    "karnataka": [15.3173, 75.7139],
    "kerala": [10.8505, 76.2711],
    "madhyapradesh": [22.9734, 78.6569],
    "maharashtra": [19.7515, 75.7139],
    "manipur": [24.6637, 93.9063],
    "meghalaya": [25.4670, 91.3662],
    "mizoram": [23.1645, 92.9375],
    "nagaland": [26.1584, 94.5622],
    "odisha": [20.9517, 85.0985],
    "punjab": [31.1471, 75.3412],
    "rajasthan": [27.0238, 74.2179],
    "sikkim": [27.5330, 88.5122],
    "tamilnadu": [11.1271, 78.6569],
    "telangana": [18.1124, 79.0193],
    "tripura": [23.9408, 91.9882],
    "uttarpradesh": [26.8467, 80.9462],
    "uttarakhand": [30.0668, 79.0193],
    "westbengal": [22.9868, 87.8550]
};


// ----------------------------------
// STATE SLUGS
// ----------------------------------

function normalizeStateName(name) {
    return String(name || "")
        .toLowerCase()
        .normalize("NFD")
        .replace(/[\u0300-\u036f]/g, "")
        .replace(/&/g, "and")
        .replace(/[^a-z0-9]/g, "");
}

const stateSlugs = {
    "andhrapradesh": "andhra-pradesh",
    "arunachalpradesh": "arunachal-pradesh",
    "assam": "assam",
    "bihar": "bihar",
    "chhattisgarh": "chhattisgarh",
    "goa": "goa",
    "gujarat": "gujarat",
    "haryana": "haryana",
    "himachalpradesh": "himachal-pradesh",
    "jharkhand": "jharkhand",
    "karnataka": "karnataka",
    "kerala": "kerala",
    "madhyapradesh": "madhya-pradesh",
    "maharashtra": "maharashtra",
    "manipur": "manipur",
    "meghalaya": "meghalaya",
    "mizoram": "mizoram",
    "nagaland": "nagaland",
    "odisha": "odisha",
    "orissa": "odisha",
    "punjab": "punjab",
    "rajasthan": "rajasthan",
    "sikkim": "sikkim",
    "tamilnadu": "tamil-nadu",
    "telangana": "telangana",
    "tripura": "tripura",
    "uttarpradesh": "uttar-pradesh",
    "uttarakhand": "uttarakhand",
    "uttaranchal": "uttarakhand",
    "westbengal": "west-bengal",

    "andamanandnicobarislands": "andaman-and-nicobar-islands",
    "chandigarh": "chandigarh",
    "delhi": "delhi",
    "nctofdelhi": "delhi",
    "nationalcapitalterritoryofdelhi": "delhi",
    "jammuandkashmir": "jammu-and-kashmir",
    "jammukashmir": "jammu-and-kashmir",
    "ladakh": "ladakh",
    "lakshadweep": "lakshadweep",
    "puducherry": "puducherry",
    "pondicherry": "puducherry",
    "dadranagarhavelianddamananddiu": "dnh-and-dd",
    "dadraandnagarhavelianddamananddiu": "dnh-and-dd",
    "dadranagarhaveli": "dnh-and-dd",
    "damananddiu": "dnh-and-dd"
};

function getStateSlug(state) {
    return stateSlugs[normalizeStateName(state)] || null;
}


// ----------------------------------
// WEATHER CODES
// ----------------------------------

function getWeatherInfo(code) {

    const conditions = {
        0: ["Clear Sky", "☀️", "sunny"],
        1: ["Mainly Clear", "🌤️", "sunny"],
        2: ["Partly Cloudy", "⛅", "cloudy"],
        3: ["Overcast", "☁️", "cloudy"],
        45: ["Foggy", "🌫️", "cloudy"],
        48: ["Foggy", "🌫️", "cloudy"],
        51: ["Light Drizzle", "🌦️", "rain"],
        53: ["Drizzle", "🌦️", "rain"],
        55: ["Heavy Drizzle", "🌧️", "rain"],
        61: ["Light Rain", "🌧️", "rain"],
        63: ["Moderate Rain", "🌧️", "rain"],
        65: ["Heavy Rain", "🌧️", "rain"],
        71: ["Light Snow", "🌨️", "snow"],
        73: ["Moderate Snow", "❄️", "snow"],
        75: ["Heavy Snow", "❄️", "snow"],
        77: ["Snow Grains", "❄️", "snow"],
        80: ["Rain Showers", "🌦️", "rain"],
        81: ["Moderate Showers", "🌧️", "rain"],
        82: ["Heavy Showers", "⛈️", "storm"],
        85: ["Snow Showers", "🌨️", "snow"],
        86: ["Heavy Snow", "❄️", "snow"],
        95: ["Thunderstorm", "⛈️", "storm"],
        96: ["Thunderstorm", "⛈️", "storm"],
        99: ["Heavy Thunderstorm", "⛈️", "storm"]
    };

    return conditions[code] || ["Unknown", "🌍", "cloudy"];
}


// ----------------------------------
// WEATHER EFFECTS
// ----------------------------------

function clearEffects() {
    document.getElementById("effects").innerHTML = "";
    document.getElementById("map-tint").className = "";
}

function createWeatherEffect(type) {

    clearEffects();

    const container = document.getElementById("effects");
    const tint = document.getElementById("map-tint");

    tint.className = type;

    // RAIN

    if (type === "rain" || type === "storm") {

        const rainCount = type === "storm" ? 260 : 220;

        const mist = document.createElement("div");
        mist.className = "rain-mist";
        container.appendChild(mist);

        for (let i = 0; i < rainCount; i++) {

            const drop = document.createElement("div");
            drop.className = "raindrop";

            drop.style.left = Math.random() * 115 + "%";

            drop.style.setProperty(
                "--length",
                (30 + Math.random() * 55) + "px"
            );

            drop.style.setProperty(
                "--speed",
                (0.45 + Math.random() * 0.65) + "s"
            );

            drop.style.setProperty(
                "--opacity",
                (0.45 + Math.random() * 0.55)
            );

            drop.style.animationDelay = (-Math.random() * 3) + "s";

            container.appendChild(drop);
        }
    }

    // SNOW

    if (type === "snow") {

        for (let i = 0; i < 160; i++) {

            const snow = document.createElement("div");
            snow.className = "snowflake";

            snow.style.left = Math.random() * 100 + "%";

            snow.style.setProperty(
                "--size",
                (2 + Math.random() * 5) + "px"
            );

            snow.style.setProperty(
                "--speed",
                (6 + Math.random() * 9) + "s"
            );

            snow.style.setProperty(
                "--drift",
                (20 + Math.random() * 80) + "px"
            );

            snow.style.animationDelay = (-Math.random() * 12) + "s";

            container.appendChild(snow);
        }
    }

    // SUNNY

    if (type === "sunny") {

        const rays = document.createElement("div");
        rays.className = "sun-rays";

        const sun = document.createElement("div");
        sun.className = "sunlight";

        container.appendChild(rays);
        container.appendChild(sun);
    }

    // CLOUDY

    if (type === "cloudy" || type === "storm") {

        const cloudCount = type === "storm" ? 10 : 9;

        for (let i = 0; i < cloudCount; i++) {

            const cloud = document.createElement("div");
            cloud.className = "cloud";

            cloud.style.top = (5 + Math.random() * 75) + "%";

            cloud.style.setProperty(
                "--cloud-width",
                (250 + Math.random() * 350) + "px"
            );

            cloud.style.setProperty(
                "--cloud-height",
                (70 + Math.random() * 70) + "px"
            );

            cloud.style.setProperty(
                "--cloud-opacity",
                (0.45 + Math.random() * 0.35)
            );

            cloud.style.setProperty(
                "--duration",
                (35 + Math.random() * 35) + "s"
            );

            cloud.style.animationDelay = (-Math.random() * 40) + "s";

            container.appendChild(cloud);
        }
    }

    // LIGHTNING

    if (type === "storm") {

        const darkness = document.createElement("div");
        darkness.className = "storm-darkness";

        const lightning = document.createElement("div");
        lightning.className = "lightning";

        container.appendChild(darkness);
        container.appendChild(lightning);
    }
}


// ----------------------------------
// MAP INITIALIZATION
// ----------------------------------

function initializeMap(latitude, longitude, city) {

    const mapPanel = document.getElementById("map-panel");
    mapPanel.style.display = "block";

    if (!map) {

        map = L.map("map", {
            zoomControl: false
        }).setView([latitude, longitude], 10);

        L.tileLayer(
            "https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png",
            {
                attribution: "&copy; OpenStreetMap contributors",
                maxZoom: 19,
                zIndex: 1
            }
        ).addTo(map);

    } else {
        map.setView([latitude, longitude], 10);
    }

    if (mapMarker) {
        map.removeLayer(mapMarker);
        mapMarker = null;
    }

    if (stateLayer) {
        map.removeLayer(stateLayer);
        stateLayer = null;
    }

    const animatedIcon = L.divIcon({
        className: "",
        html: '<div class="city-marker"></div>',
        iconSize: [20, 20],
        iconAnchor: [10, 10]
    });

    mapMarker = L.marker([latitude, longitude], {
        icon: animatedIcon
    })
    .addTo(map)
    .bindPopup("<b>" + city + "</b>")
    .openPopup();

    setTimeout(() => {
        map.invalidateSize();
    }, 500);
}


// ----------------------------------
// STATE BOUNDARY
// ----------------------------------

async function showStateBoundary(state) {

    try {

        const slug = getStateSlug(state);

        if (!slug) {
            console.log("State boundary not available:", state);
            return;
        }

        const geoURL =
            "https://cdn.jsdelivr.net/gh/udit-001/india-maps-data@main/geojson/states/"
            + slug + ".geojson";

        const response = await fetch(geoURL);

        if (!response.ok) {
            throw new Error("Boundary unavailable: " + slug);
        }

        const geoData = await response.json();

        if (!geoData.features || geoData.features.length === 0) {
            throw new Error("No boundary data found.");
        }

        if (stateLayer) {
            map.removeLayer(stateLayer);
        }

        stateLayer = L.geoJSON(geoData, {

            style: function() {
                return {
                    color: "#00eaff",
                    weight: 3,
                    opacity: 1,
                    fillColor: "#168bdb",
                    fillOpacity: 0.20,
                    dashArray: "12 8"
                };
            },

            onEachFeature: function(feature, layer) {
                layer.bindTooltip(state, { sticky: true });
            }

        }).addTo(map);

        map.flyToBounds(stateLayer.getBounds(), {
            padding: [70, 70],
            duration: 2.5,
            maxZoom: 8
        });

        setTimeout(() => map.invalidateSize(), 1000);

    } catch (error) {
        console.error("State boundary error:", error);
    }
}


// ----------------------------------
// SEARCH WEATHER
// ----------------------------------

async function searchWeather() {

    const input = document.getElementById("city-input");
    const city = input.value.trim();
    const message = document.getElementById("message");

    if (!city) {
        message.innerText = "Please enter a city or state name.";
        return;
    }

    message.innerText = "🌍 Finding location...";

    try {

        const normalizedInput = normalizeStateName(city);

        // Check if the user entered an Indian state directly.

        let location = null;

        if (stateCenters[normalizedInput]) {

            const center = stateCenters[normalizedInput];

            location = {
                latitude: center[0],
                longitude: center[1],
                name: city,
                admin1: city,
                country: "India",
                country_code: "IN"
            };

        } else {

            const geoURL =
                "https://geocoding-api.open-meteo.com/v1/search?name="
                + encodeURIComponent(city)
                + "&count=10&language=en&format=json";

            const geoResponse = await fetch(geoURL);

            if (!geoResponse.ok) {
                throw new Error("Location service unavailable.");
            }

            const geoData = await geoResponse.json();

            if (!geoData.results || geoData.results.length === 0) {
                message.innerText = "City not found. Try another city.";
                return;
            }

            const indianResults = geoData.results.filter(
                item => item.country_code === "IN"
            );

            location = indianResults.length > 0
                ? indianResults[0]
                : geoData.results[0];
        }

        const latitude = location.latitude;
        const longitude = location.longitude;
        const cityName = location.name;
        const state = location.admin1 || "";
        const country = location.country || "India";

        message.innerText = "🌍 Loading weather and map...";

        // WEATHER API

        const weatherURL =
            "https://api.open-meteo.com/v1/forecast"
            + "?latitude=" + latitude
            + "&longitude=" + longitude
            + "&current=temperature_2m,relative_humidity_2m,apparent_temperature,precipitation,weather_code,wind_speed_10m"
            + "&timezone=auto";

        const weatherResponse = await fetch(weatherURL);

        if (!weatherResponse.ok) {
            throw new Error("Weather service unavailable.");
        }

        const weatherData = await weatherResponse.json();
        const weather = weatherData.current;

        const info = getWeatherInfo(weather.weather_code);

        const description = info[0];
        const icon = info[1];
        const effect = info[2];

        // HIDE EARTH

        document.getElementById("globe-container").style.opacity = "0";
        document.getElementById("globe-container").style.pointerEvents = "none";

        // SHOW WEATHER PANEL

        const panel = document.getElementById("weather-panel");

        panel.style.display = "block";
        panel.style.animation = "none";
        panel.offsetHeight;
        panel.style.animation = "weatherAppear 0.8s ease forwards";

        document.getElementById("weather-icon").innerText = icon;

        document.getElementById("temperature").innerText =
            weather.temperature_2m + "°C";

        document.getElementById("weather-description").innerText =
            description;

        document.getElementById("city-location").innerText =
            cityName + ", " + state + ", " + country;

        document.getElementById("weather-details").innerHTML =
            "💧 Humidity: " + weather.relative_humidity_2m + "%<br>" +
            "💨 Wind: " + weather.wind_speed_10m + " km/h<br>" +
            "🌧️ Precipitation: " + weather.precipitation + " mm";

        // SHOW MAP FIRST

        initializeMap(latitude, longitude, cityName);

        // UPDATE LOCATION TITLE

        document.getElementById("map-location-label").style.display = "block";

        document.getElementById("map-city-name").innerText =
            cityName.toUpperCase();

        document.getElementById("map-state-name").innerText =
            state
                ? state.toUpperCase() + ", " + country.toUpperCase()
                : country.toUpperCase();

        // LOAD STATE BOUNDARY

        if (location.country_code === "IN" && state) {
            await showStateBoundary(state);
        }

        // START WEATHER EFFECTS AFTER MAP RENDERS

        setTimeout(() => {

            requestAnimationFrame(() => {

                requestAnimationFrame(() => {

                    createWeatherEffect(effect);

                });

            });

        }, 300);

        // BACK BUTTON

        document.getElementById("back-button").style.display = "block";

        message.innerText = "✓ Live weather for " + cityName;

    } catch (error) {

        console.error(error);

        message.innerText =
            "Unable to load data. Check your internet and try again.";

    }
}


// ----------------------------------
// BACK TO EARTH
// ----------------------------------

function backToEarth() {

    document.getElementById("map-panel").style.display = "none";

    document.getElementById("globe-container").style.opacity = "1";

    document.getElementById("globe-container").style.pointerEvents = "auto";

    document.getElementById("weather-panel").style.display = "none";

    document.getElementById("back-button").style.display = "none";

    document.getElementById("map-location-label").style.display = "none";

    clearEffects();

    document.getElementById("message").innerText =
        "🌍 Ready to explore. Search another city!";

    if (mapMarker && map) {
        map.removeLayer(mapMarker);
        mapMarker = null;
    }

    if (stateLayer && map) {
        map.removeLayer(stateLayer);
        stateLayer = null;
    }

    globe.pointOfView({
        lat: 22.5,
        lng: 82.0,
        altitude: 2.1
    }, 2000);

    globe.controls().autoRotate = true;
}


// ----------------------------------
// ENTER KEY
// ----------------------------------

document.getElementById("city-input")
.addEventListener("keydown", function(event) {

    if (event.key === "Enter") {
        searchWeather();
    }

});


// ----------------------------------
// INITIAL MESSAGE
// ----------------------------------

setTimeout(() => {

    document.getElementById("message").innerText =
        "🌍 Ready to explore. Search any city!";

}, 2200);

</script>

</body>
</html>
"""


components.html(
    html,
    height=900,
    scrolling=False
)