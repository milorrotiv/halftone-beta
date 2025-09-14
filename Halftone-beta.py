# app.py -- Halftone_Beta -- Updated Version with System Fonts
# Assets required alongside this file:
# - Icon_HalftoneBeta_256p.png (also used as favicon)
# - JetBrainsMono-Regular.woff2
# - JetBrainsMono-Bold.woff2

import os, sys, threading, webbrowser
from flask import Flask, render_template_string, send_from_directory
from flask_cors import CORS

def resource_path():
    return getattr(sys, "_MEIPASS", os.path.abspath(os.path.dirname(__file__)))

BASE_DIR = resource_path()
ASSETS_DIR = BASE_DIR

app = Flask(__name__)
CORS(app)

@app.after_request
def no_cache(resp):
    resp.headers["Cache-Control"] = "no-store, no-cache, must-revalidate, max-age=0"
    resp.headers["Pragma"] = "no-cache"
    resp.headers["Expires"] = "0"
    return resp

HTML = r"""<!doctype html>
<html>
<head>
<meta charset="utf-8"/>
<title>Halftone_Beta</title>
<meta name="viewport" content="width=device-width,initial-scale=1"/>
<link rel="icon" type="image/png" href="/favicon.ico?v=31"/>
<script src="https://cdnjs.cloudflare.com/ajax/libs/p5.js/1.7.0/p5.min.js?v=31"></script>
<style>
@font-face{
font-family:'JetBrains Mono';
src:url('/assets/JetBrainsMono-Regular.woff2?v=31') format('woff2');
font-weight:400;font-style:normal;font-display:swap;
}
@font-face{
font-family:'JetBrains Mono';
src:url('/assets/JetBrainsMono-Bold.woff2?v=31') format('woff2');
font-weight:700;font-style:normal;font-display:swap;
}
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:'JetBrains Mono',monospace;background:#1a1a1a;color:#000;height:100vh;overflow:hidden;display:flex}
.sidebar{width:400px;background:#f5f5f5;padding:20px 24px;border-right:1px solid #ddd;overflow-y:auto}
.brand{display:flex;align-items:center;gap:12px;margin-bottom:20px}
.brand img{width:24px;height:24px;object-fit:contain}
.title{font-size:15px;font-weight:700;letter-spacing:0.5px}
.main-area{flex:1;background:#000;display:flex;align-items:center;justify-content:center;position:relative;overflow:auto}
.status-text{position:absolute;bottom:10px;left:50%;transform:translateX(-50%);color:#666;font:11px 'JetBrains Mono',monospace}

/* Filter tabs - Updated layout: 3 per row */
.filter-tabs{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-bottom:20px}
.filter-tab{padding:10px 16px;background:#e5e5e5;border:none;font:12px 'JetBrains Mono',monospace;font-weight:400;color:#000;cursor:pointer;border-radius:8px;transition:all 0.2s}
.filter-tab:hover{background:#d0d0d0}
.filter-tab.active{background:#000;color:#fff;font-weight:700}

/* Quick Styles */
.quick-styles{display:flex;gap:8px;margin-bottom:16px;flex-wrap:wrap}
.quick-style{padding:8px 14px;background:#e5e5e5;border:none;font:11px 'JetBrains Mono',monospace;color:#000;cursor:pointer;border-radius:6px;transition:all 0.2s}
.quick-style:hover{background:#d0d0d0}
.quick-style.active{background:#000;color:#fff;font-weight:700}

.section{margin-bottom:24px;padding-bottom:20px;border-bottom:1px solid #ccc}
h2{font-size:12px;color:#666;text-transform:uppercase;margin:10px 0 14px;letter-spacing:0.5px;font-weight:400}
.control-group{margin-bottom:16px}
.control-label{font-size:12px;margin-bottom:6px;display:flex;justify-content:space-between}
.control-value{min-width:45px;text-align:right;font-family:'JetBrains Mono',monospace}
input[type=range]{width:100%;height:2px;background:#ccc;margin-top:8px;-webkit-appearance:none}
input[type=range]::-webkit-slider-thumb{-webkit-appearance:none;width:14px;height:14px;background:#000;border-radius:50%;cursor:pointer}
input[type=range]::-moz-range-thumb{width:14px;height:14px;background:#000;border-radius:50%;cursor:pointer;border:none}
select{width:100%;padding:8px 10px;border:1px solid #ccc;background:#fff;font:12px 'JetBrains Mono',monospace;border-radius:4px}
.inline-options{display:flex;gap:16px;flex-wrap:wrap}
.inline-options label{font-size:12px;cursor:pointer;display:flex;align-items:center;gap:6px}
input[type="checkbox"],input[type="radio"]{cursor:pointer}

/* Upload area - Reduced height */
.upload-area{border:2px dashed #999;padding:20px 20px;text-align:center;background:#fff;cursor:pointer;border-radius:8px;transition:all 0.3s}
.upload-area:hover{border-color:#666;background:#f9f9f9}
.upload-title{font-size:14px;font-weight:500;margin-bottom:8px}
.upload-subtitle{font-size:11px;color:#666;margin-bottom:8px}
.file-types{font-size:11px;color:#666;margin-top:8px}
#fileInput{display:none}

.filter-controls{display:none}
.filter-controls.active{display:block}

.export-section{margin-bottom:16px}

/* Updated export button */
.export-btn{width:100%;padding:16px;background:#000;color:#fff;border:none;font:14px 'JetBrains Mono',monospace;font-weight:700;cursor:pointer;border-radius:6px;transition:all 0.2s;text-align:center}
.export-btn:hover{background:#333}
</style>
</head>
<body>
<div class="sidebar">
<div class="brand">
<img src="/assets/Icon_HalftoneBeta_256p.png?v=31" alt="icon" onerror="this.style.display='none'"/>
<div class="title">HALFTONE BETA</div>
</div>

<!-- Updated filter tabs: 3 per row, LINES first -->
<div class="filter-tabs">
<button class="filter-tab active" data-filter="lines">LINES</button>
<button class="filter-tab" data-filter="dots">DOTS</button>
<button class="filter-tab" data-filter="dithering">DITHERING</button>
<button class="filter-tab" data-filter="pixels">PIXELS</button>
<button class="filter-tab" data-filter="ascii">ASCII</button>
<button class="filter-tab" data-filter="glitch">GLITCH</button>
</div>

<div class="section">
<input type="file" id="fileInput" accept="image/*">
<div class="upload-area" onclick="document.getElementById('fileInput').click()">
<div class="upload-title">Upload image</div>
<div class="upload-subtitle">Click or drag & drop<br>cmd/ctrl + O</div>
</div>
<div class="file-types">[.jpg|.png|.webp|.gif] Max 10mb</div>
</div>

<div class="section">
<div class="control-group">
<div class="control-label"><span>Canvas Width</span><span class="control-value" id="canvasSizeVal">600</span></div>
<input type="range" id="canvasSize" min="200" max="1080" value="600" autocomplete="off">
</div>
</div>

<!-- Color mode + invert + hue -->
<div class="section">
<div class="control-group">
<div class="control-label"><span>Color Mode</span><span></span></div>
<div class="inline-options">
<label><input type="radio" name="globalColorMode" value="bw" checked> Black & White</label>
<label><input type="radio" name="globalColorMode" value="color"> Color</label>
<label><input type="radio" name="globalColorMode" value="grayscale"> Grey Scale</label>
</div>
</div>
<div class="control-group">
<div class="inline-options"><label><input type="checkbox" id="invertToggle"> Invert</label></div>
</div>
<div class="control-group color-only" style="display:none">
<div class="control-label"><span>Hue</span><span class="control-value" id="hueVal">0</span></div>
<input type="range" id="hue" min="0" max="360" value="0" autocomplete="off">
</div>
<div class="control-group color-only" style="display:none">
<div class="control-label"><span>Color Count</span><span class="control-value" id="colorCountVal">16</span></div>
<input type="range" id="colorCount" min="2" max="32" value="16" autocomplete="off">
</div>
</div>

<div class="section">
<h2>Image Preprocessing</h2>
<div class="control-group"><div class="control-label"><span>Blur</span><span class="control-value" id="blurVal">1</span></div><input type="range" id="blur" min="0" max="10" value="1" step="0.1" autocomplete="off"></div>
<div class="control-group"><div class="control-label"><span>Grain</span><span class="control-value" id="grainVal">0.15</span></div><input type="range" id="grain" min="0" max="1" value="0.15" step="0.01" autocomplete="off"></div>
<div class="control-group"><div class="control-label"><span>Gamma</span><span class="control-value" id="gammaVal">1.5</span></div><input type="range" id="gamma" min="0.1" max="3" value="1.5" step="0.1" autocomplete="off"></div>
<div class="control-group"><div class="control-label"><span>Black Point</span><span class="control-value" id="blackPointVal">83</span></div><input type="range" id="blackPoint" min="0" max="255" value="83" autocomplete="off"></div>
<div class="control-group"><div class="control-label"><span>White Point</span><span class="control-value" id="whitePointVal">152</span></div><input type="range" id="whitePoint" min="0" max="255" value="152" autocomplete="off"></div>
<div class="control-group">
<div class="inline-options"><label><input type="checkbox" id="showFilter" checked> Show Filter</label></div>
</div>
</div>

<!-- Lines -->
<div class="filter-controls active" id="lines-controls">
<div class="section">
<h2>Quick Styles</h2>
<div class="quick-styles">
<button class="quick-style active" data-preset="default">Default</button>
<button class="quick-style" data-preset="etching">Etching</button>
<button class="quick-style" data-preset="woodcut">Woodcut</button>
<button class="quick-style" data-preset="hatching">Hatching</button>
</div>
</div>
<div class="section">
<div class="control-group">
<label style="font-size:12px;">Grid Type</label>
<select id="lineGridType">
<option value="regular">Regular</option>
<option value="bendary">Bendary</option>
</select>
</div>
<div class="control-group"><div class="control-label"><span>Angle</span><span class="control-value" id="lineAngleVal">0</span></div><input type="range" id="lineAngle" min="0" max="360" value="0" autocomplete="off"></div>
<div class="control-group"><div class="control-label"><span>Spacing</span><span class="control-value" id="lineSpacingVal">8</span></div><input type="range" id="lineSpacing" min="2" max="80" value="8" autocomplete="off"></div>
<div class="control-group"><div class="control-label"><span>Min Thickness</span><span class="control-value" id="lineMinThickVal">1</span></div><input type="range" id="lineMinThick" min="1" max="20" value="1" autocomplete="off"></div>
<div class="control-group"><div class="control-label"><span>Max Thickness</span><span class="control-value" id="lineMaxThickVal">4</span></div><input type="range" id="lineMaxThick" min="1" max="40" value="4" autocomplete="off"></div>
<div class="control-group"><div class="control-label"><span>Threshold</span><span class="control-value" id="lineThresholdVal">128</span></div><input type="range" id="lineThreshold" min="0" max="255" value="128" autocomplete="off"></div>
</div>
</div>

<!-- Dots -->
<div class="filter-controls" id="dots-controls">
<div class="section">
<h2>Quick Styles</h2>
<div class="quick-styles">
<button class="quick-style active" data-preset="default">Default</button>
<button class="quick-style" data-preset="newsprint">Newsprint</button>
<button class="quick-style" data-preset="roy">Roy</button>
<button class="quick-style" data-preset="seurat">Seurat</button>
</div>
</div>
<div class="section">
<div class="control-group">
<div class="control-label"><span>Dot Shape</span><span></span></div>
<div class="inline-options">
<label><input type="radio" name="dotShape" value="circle" checked> Dots</label>
<label><input type="radio" name="dotShape" value="square"> Squares</label>
</div>
</div>
<div class="control-group">
<label style="font-size:12px;">Grid Type</label>
<select id="dotGridType">
<option value="regular">Regular</option>
<option value="bendary">Bendary</option>
<option value="hexagonal">Hexagonal</option>
</select>
</div>
<div class="control-group"><div class="control-label"><span>Threshold</span><span class="control-value" id="thresholdVal">128</span></div><input type="range" id="threshold" min="0" max="255" value="128" autocomplete="off"></div>
<div class="control-group"><div class="control-label"><span>Grid Angle</span><span class="control-value" id="gridAngleVal">0</span></div><input type="range" id="gridAngle" min="0" max="360" value="0" autocomplete="off"></div>
<div class="control-group"><div class="control-label"><span>Min Dot Size</span><span class="control-value" id="minDotSizeVal">5</span></div><input type="range" id="minDotSize" min="1" max="20" value="5" autocomplete="off"></div>
<div class="control-group"><div class="control-label"><span>Max Dot Size</span><span class="control-value" id="maxDotSizeVal">8</span></div><input type="range" id="maxDotSize" min="1" max="40" value="8" autocomplete="off"></div>
<div class="control-group"><div class="control-label"><span>Spacing</span><span class="control-value" id="spacingVal">10</span></div><input type="range" id="spacing" min="3" max="80" value="10" autocomplete="off"></div>
<div class="control-group"><div class="control-label"><span>Noise</span><span class="control-value" id="dotNoiseVal">0</span></div><input type="range" id="dotNoise" min="0" max="20" value="0" autocomplete="off"></div>
</div>
</div>

<!-- Pixels -->
<div class="filter-controls" id="pixels-controls">
<div class="section">
<h2>Quick Styles</h2>
<div class="quick-styles">
<button class="quick-style active" data-preset="default">Default</button>
<button class="quick-style" data-preset="atari">Atari</button>
<button class="quick-style" data-preset="minecraft">Minecraft</button>
<button class="quick-style" data-preset="stained">Stained</button>
</div>
</div>
<div class="section">
<div class="control-group">
<label style="font-size:12px;">Mosaic</label>
<select id="pixelMosaic">
<option value="square">Square</option>
<option value="triangular">Triangular</option>
<option value="hexagon">Hexagon</option>
</select>
</div>
<div class="control-group"><div class="control-label"><span>Pixel Scale</span><span class="control-value" id="squareScaleVal">8</span></div><input type="range" id="squareScale" min="2" max="60" value="8" autocomplete="off"></div>
<div class="control-group"><div class="control-label"><span>Grid Angle</span><span class="control-value" id="pixAngleVal">0</span></div><input type="range" id="pixAngle" min="0" max="360" value="0" autocomplete="off"></div>
</div>
</div>

<!-- Dithering -->
<div class="filter-controls" id="dithering-controls">
<div class="section">
<h2>Quick Styles</h2>
<div class="quick-styles">
<button class="quick-style active" data-preset="default">Default</button>
<button class="quick-style" data-preset="gameboy">Game Boy</button>
<button class="quick-style" data-preset="macpaint">MacPaint</button>
<button class="quick-style" data-preset="teletext">Teletext</button>
</div>
</div>
<div class="section">
<div class="control-group"><div class="control-label"><span>Pattern</span><span></span></div>
<select id="ditherPattern">
<option value="floyd">Floyd-Steinberg</option>
<option value="atkinson">Atkinson</option>
<option value="bayer">Bayer</option>
<option value="random">Random</option>
</select>
</div>
<div class="control-group"><div class="control-label"><span>Threshold</span><span class="control-value" id="ditherThreshVal">128</span></div><input type="range" id="ditherThresh" min="0" max="255" value="128" autocomplete="off"></div>
<div class="control-group"><div class="control-label"><span>Pixel Scale</span><span class="control-value" id="pixelScaleVal">3</span></div><input type="range" id="pixelScale" min="1" max="32" value="3" autocomplete="off"></div>
</div>
</div>

<!-- ASCII - With system fonts -->
<div class="filter-controls" id="ascii-controls">
<div class="section">
<h2>Quick Styles</h2>
<div class="quick-styles">
<button class="quick-style active" data-preset="default">Default</button>
<button class="quick-style" data-preset="terminal">Terminal</button>
<button class="quick-style" data-preset="typewriter">Typewriter</button>
<button class="quick-style" data-preset="matrix">Matrix</button>
</div>
</div>
<div class="section">
<h2>ASCII Settings</h2>
<div class="control-group">
<div class="control-label"><span>ASCII Gradient</span><span></span></div>
<select id="asciiGradient">
<option>Alphabetic</option>
<option selected>Alphanumeric</option>
<option>Arrow</option>
<option>Code Page 437</option>
<option>Extended High</option>
<option>Gray Scale</option>
<option>Minimalist</option>
<option>Math Symbols</option>
<option>Normal</option>
<option>Numerical</option>
<option>Max</option>
<option>Dollar Sign</option>
<option>Genetic Code</option>
<option>Cross</option>
<option>Python</option>
</select>
</div>
<div class="control-group">
<label style="font-size:12px;">Font</label>
<select id="asciiFont">
<option value="Courier, Lucida Console, monospace">Lucida Console</option>
<option value="Courier New, monospace">Courier New</option>
<option value="Impact, sans-serif">Impact</option>
<option value="Georgia, serif">Georgia</option>
<option value="Arial, sans-serif">Arial</option>
</select>
</div>
<div class="control-group"><div class="control-label"><span>Characters</span><span class="control-value" id="asciiCharsVal">40</span></div><input type="range" id="asciiChars" min="10" max="1000" value="40" autocomplete="off"></div>
<div class="control-group"><div class="control-label"><span>Scale</span><span class="control-value" id="asciiScaleVal">1</span></div><input type="range" id="asciiScale" min="0.5" max="3" step="0.1" value="1" autocomplete="off"></div>
<div class="control-group"><div class="control-label"><span>Spacing X</span><span class="control-value" id="asciiSpacingXVal">0</span></div><input type="range" id="asciiSpacingX" min="-50" max="200" step="1" value="0" autocomplete="off"></div>
<div class="control-group"><div class="control-label"><span>Spacing Y</span><span class="control-value" id="asciiSpacingYVal">0</span></div><input type="range" id="asciiSpacingY" min="-50" max="200" step="1" value="0" autocomplete="off"></div>
<div class="control-group"><div class="control-label"><span>Brightness</span><span class="control-value" id="asciiBrightVal">100</span></div><input type="range" id="asciiBright" min="0" max="200" value="100" autocomplete="off"></div>
<div class="control-group"><div class="control-label"><span>Contrast</span><span class="control-value" id="asciiContrastVal">50</span></div><input type="range" id="asciiContrast" min="0" max="100" value="50" autocomplete="off"></div>
<div class="control-group"><div class="control-label"><span>Sharpness</span><span class="control-value" id="asciiSharpVal">1</span></div><input type="range" id="asciiSharp" min="0" max="6" value="1" autocomplete="off"></div>
<div class="control-group"><div class="control-label"><span>Thresholding</span><span class="control-value" id="asciiThreshVal">100</span></div><input type="range" id="asciiThresh" min="0" max="200" value="100" autocomplete="off"></div>
<div class="control-group"><div class="control-label"><span>Edge Detection</span><span class="control-value" id="asciiEdgeVal">1</span></div><input type="range" id="asciiEdge" min="1" max="3" value="1" autocomplete="off"></div>
</div>
</div>

<!-- Glitch -->
<div class="filter-controls" id="glitch-controls">
<div class="section">
<h2>Quick Styles</h2>
<div class="quick-styles">
<button class="quick-style active" data-preset="default">Default</button>
<button class="quick-style" data-preset="digital-decay">Digital Decay</button>
<button class="quick-style" data-preset="signal-loss">Signal Loss</button>
<button class="quick-style" data-preset="data-corruption">Data Corruption</button>
</div>
</div>
<div class="section">
<div class="control-group"><div class="control-label"><span>Glitch Intensity</span><span class="control-value" id="glitchIntensityVal">50</span></div><input type="range" id="glitchIntensity" min="0" max="100" value="50" autocomplete="off"></div>
<div class="control-group"><div class="control-label"><span>Pixel Size</span><span class="control-value" id="glitchPixelVal">4</span></div><input type="range" id="glitchPixel" min="1" max="16" value="4" autocomplete="off"></div>
<div class="control-group"><div class="control-label"><span>Shift Amount</span><span class="control-value" id="glitchShiftVal">10</span></div><input type="range" id="glitchShift" min="0" max="50" value="10" autocomplete="off"></div>
<div class="control-group"><div class="control-label"><span>Color Separation</span><span class="control-value" id="glitchColorSepVal">5</span></div><input type="range" id="glitchColorSep" min="0" max="20" value="5" autocomplete="off"></div>
<div class="control-group"><div class="control-label"><span>Scan Lines</span><span class="control-value" id="glitchScanVal">0</span></div><input type="range" id="glitchScan" min="0" max="10" value="0" autocomplete="off"></div>
</div>
</div>

<div class="section">
<div class="export-section">
<label><input type="radio" name="format" value="png" checked> PNG</label>
<label><input type="radio" name="format" value="svg"> SVG</label>
</div>
<button class="export-btn" id="exportBtn">EXPORT IMAGE<br><span style="font-size:10px;opacity:.7">cmd + S</span></button>
</div>
</div>

<div class="main-area">
<div id="canvasContainer"></div>
<div class="status-text" id="status">Ready</div>
</div>

<script>
// helpers
function $(id){return document.getElementById(id)}
function updateLabel(id,v){const el=$(id+'Val'); if(el) el.textContent=v}
function radians(d){return d*Math.PI/180}
function toHex(v){let h=v.toString(16); if(h.length<2) h='0'+h; return h}
function rgbToHex(r,g,b){return '#'+toHex(Math.round(r))+toHex(Math.round(g))+toHex(Math.round(b))}

// color utils
function rgbToHsl(r,g,b){r/=255;g/=255;b/=255;let max=Math.max(r,g,b),min=Math.min(r,g,b),h,s,l=(max+min)/2;if(max===min){h=s=0}else{let d=max-min;s=l>0.5?d/(2-max-min):d/(max+min);switch(max){case r:h=(g-b)/d+(g<b?6:0);break;case g:h=(b-r)/d+2;break;case b:h=(r-g)/d+4}h/=6}return[h,s,l]}
function hslToRgb(h,s,l){function hue2rgb(p,q,t){if(t<0)t+=1;if(t>1)t-=1;if(t<1/6)return p+(q-p)*6*t;if(t<1/2)return q;if(t<2/3)return p+(q-p)*(2/3-t)*6;return p}let r,g,b;if(s===0){r=g=b=l}else{let q=l<.5?l*(1+s):(l+s-l*s),p=2*l-q;r=hue2rgb(p,q,h+1/3);g=hue2rgb(p,q,h);b=hue2rgb(p,q,h-1/3)}return[Math.round(r*255),Math.round(g*255),Math.round(b*255)]}
function hueRotateRGB(r,g,b,deg){const hsl=rgbToHsl(r,g,b);let h=(hsl[0]*360+deg)%360;if(h<0)h+=360;const c=hslToRgb(h/360,hsl[1],hsl[2]);return c}
function invertRGB(r,g,b){return [255-r,255-g,255-b]}

function quantizeColor(r,g,b,colorCount){
const levels = Math.max(2, Math.round(Math.cbrt(colorCount)))
const step = 255 / (levels - 1)
r = Math.round(Math.round(r/step) * step)
g = Math.round(Math.round(g/step) * step)
b = Math.round(Math.round(b/step) * step)
return [r,g,b]
}

// background logic
function avgLuma(p){p.loadPixels();let s=0; for(let i=0;i<p.pixels.length;i+=4){s+=0.2126*p.pixels[i]+0.7152*p.pixels[i+1]+0.0722*p.pixels[i+2]} return s/(p.pixels.length/4)}
function isLightBackground(processed){ return avgLuma(processed)>=128 }
function bwBackground(lightBG, inv){ return (lightBG ^ inv) ? 255 : 0 }

let img=null, filtered=null, currentFilter='lines', canvas=null
let preprocessing={blur:1,grain:0.15,gamma:1.5,blackPoint:83,whitePoint:152}
let applyTimer=null, asciiTimer=null
let lastProcessed=null

// Global glitch data for consistency between PNG and SVG
let glitchData = null
let globalSeed = 12345

function scheduleApply(){ if(!img) return; if(applyTimer) cancelAnimationFrame(applyTimer); applyTimer=requestAnimationFrame(applyFilter) }
function setStatus(t){const s=$('status'); s.textContent=t; setTimeout(()=>s.textContent='Ready',1200)}

function setup(){ pixelDensity(1); canvas=createCanvas(600,600); canvas.parent('canvasContainer'); background(255); noLoop() }

// Updated presets with new calibrated values from PDF
const quickPresets = {
lines: {
default: {lineGridType:'regular',lineAngle:0,lineSpacing:8,lineMinThick:1,lineMaxThick:4,lineThreshold:128},
etching: {blur:1,grain:0.5,gamma:1,blackPoint:55,whitePoint:90,lineGridType:'regular',lineAngle:250,lineSpacing:7,lineMinThick:4,lineMaxThick:6,lineThreshold:70},
woodcut: {lineGridType:'bendary',lineAngle:0,lineSpacing:6,lineMinThick:2,lineMaxThick:8,lineThreshold:140},
hatching: {lineGridType:'regular',lineAngle:135,lineSpacing:4,lineMinThick:1,lineMaxThick:3,lineThreshold:120}
},
dots: {
default: {dotGridType:'regular',gridAngle:0,minDotSize:5,maxDotSize:8,spacing:10,dotNoise:0,threshold:128},
newsprint: {blur:0.5,grain:0.5,gamma:1.5,blackPoint:80,whitePoint:110,dotGridType:'regular',gridAngle:15,minDotSize:4,maxDotSize:5,spacing:5,dotNoise:2,threshold:130},
roy: {blur:2,grain:0.5,gamma:1.5,blackPoint:70,whitePoint:130,dotGridType:'bendary',gridAngle:0,minDotSize:2,maxDotSize:20,spacing:8,dotNoise:0,threshold:130},
seurat: {blur:1,grain:0.5,gamma:1.5,blackPoint:80,whitePoint:150,dotGridType:'hexagonal',gridAngle:10,minDotSize:3,maxDotSize:5,spacing:4,dotNoise:5,threshold:60}
},
pixels: {
default: {pixelMosaic:'square',squareScale:8,pixAngle:0},
atari: {blur:1,grain:0.5,gamma:1.5,blackPoint:100,whitePoint:170,pixelMosaic:'square',squareScale:16,pixAngle:0},
minecraft: {blur:1.5,grain:0.5,gamma:1.5,blackPoint:70,whitePoint:170,pixelMosaic:'square',squareScale:8,pixAngle:45},
stained: {blur:1.5,grain:0.5,gamma:1.5,blackPoint:50,whitePoint:150,pixelMosaic:'hexagon',squareScale:4,pixAngle:16}
},
dithering: {
default: {ditherPattern:'floyd',ditherThresh:128,pixelScale:3},
gameboy: {blur:1,grain:0.3,gamma:1.2,blackPoint:60,whitePoint:160,ditherPattern:'bayer',ditherThresh:160,pixelScale:3},
macpaint: {blur:0.5,grain:0.3,gamma:1.3,blackPoint:40,whitePoint:190,ditherPattern:'atkinson',ditherThresh:150,pixelScale:2},
teletext: {blur:1,grain:0.5,gamma:1.5,blackPoint:50,whitePoint:130,ditherPattern:'bayer',ditherThresh:100,pixelScale:6}
},
ascii: {
default: {asciiGradient:'Code Page 437',asciiFont:'Courier, Lucida Console, monospace',asciiChars:60,asciiScale:1.8,blur:1.5,grain:0,gamma:2.2,blackPoint:65,whitePoint:180,asciiBright:110,asciiContrast:55,asciiSharp:1,asciiThresh:95,asciiEdge:1,asciiSpacingX:5,asciiSpacingY:5},
terminal: {asciiGradient:'Extended High',asciiFont:'Courier New, monospace',asciiChars:90,asciiScale:1.8,blur:5,grain:0.2,gamma:2.5,blackPoint:35,whitePoint:284,asciiBright:105,asciiContrast:15,asciiSharp:0,asciiThresh:40,asciiEdge:1,asciiSpacingX:5,asciiSpacingY:7},
typewriter: {asciiGradient:'Alphabetic',asciiFont:'Georgia, serif',asciiChars:105,asciiScale:2.5,blur:2,grain:0.3,gamma:1.8,blackPoint:50,whitePoint:170,asciiBright:60,asciiContrast:30,asciiSharp:0,asciiThresh:5,asciiEdge:1,asciiSpacingX:3,asciiSpacingY:10},
matrix: {asciiGradient:'Numerical',asciiFont:'Arial, sans-serif',asciiChars:73,asciiScale:1.5,blur:2,grain:0.66,gamma:2,blackPoint:81,whitePoint:203,asciiBright:150,asciiContrast:50,asciiSharp:0,asciiThresh:20,asciiEdge:1,asciiSpacingX:0,asciiSpacingY:10}
},
glitch: {
default: {glitchIntensity:50,glitchPixel:4,glitchShift:10,glitchColorSep:5,glitchScan:0},
'digital-decay': {blur:0,grain:0.8,gamma:1.5,blackPoint:30,whitePoint:200,glitchIntensity:45,glitchPixel:8,glitchShift:50,glitchColorSep:3,glitchScan:6},
'signal-loss': {blur:1,grain:0.7,gamma:2.5,blackPoint:21,whitePoint:192,glitchIntensity:98,glitchPixel:13,glitchShift:50,glitchColorSep:15,glitchScan:8},
'data-corruption': {blur:0,grain:0.9,gamma:1.3,blackPoint:22,whitePoint:210,glitchIntensity:100,glitchPixel:5,glitchShift:40,glitchColorSep:15,glitchScan:7}
}
}

function applyQuickPreset(filter, preset) {
const settings = quickPresets[filter][preset]
if (!settings) return

for(const [key, value] of Object.entries(settings)) {
const el = $(key)
if (el) {
if (el.tagName === 'SELECT') {
el.value = value
} else if (el.type === 'range') {
el.value = value
updateLabel(key, value)
if (key === 'blur') preprocessing.blur = parseFloat(value)
if (key === 'grain') preprocessing.grain = parseFloat(value)
if (key === 'gamma') preprocessing.gamma = parseFloat(value)
if (key === 'blackPoint') preprocessing.blackPoint = parseInt(value, 10)
if (key === 'whitePoint') preprocessing.whitePoint = parseInt(value, 10)
}
}
}
scheduleApply()
}

let linesAngleInit=false, dotsAngleInit=false, pixelsAngleInit=false
window.onload=function(){
document.querySelectorAll('input[type="range"]').forEach(el=>{ updateLabel(el.id, el.value) })
document.querySelectorAll('.filter-tab').forEach(btn=>{ btn.addEventListener('click', ()=>selectFilter(btn.getAttribute('data-filter'))) })
document.querySelectorAll('input[type="range"], select').forEach(el=>{
el.addEventListener('input', e=>{
updateLabel(e.target.id, e.target.value)
preprocessing.blur=parseFloat($('blur').value)
preprocessing.grain=parseFloat($('grain').value)
preprocessing.gamma=parseFloat($('gamma').value)
preprocessing.blackPoint=parseInt($('blackPoint').value,10)
preprocessing.whitePoint=parseInt($('whitePoint').value,10)
scheduleApply()
})
el.addEventListener('change', scheduleApply)
})
document.querySelectorAll('input[name="dotShape"],input[name="globalColorMode"],input[name="format"]').forEach(el=>{ el.addEventListener('change', scheduleApply) })
$('invertToggle').addEventListener('change', scheduleApply)
$('showFilter').addEventListener('change', scheduleApply)

document.querySelectorAll('input[name="globalColorMode"]').forEach(el=>{
el.addEventListener('change', e=>{
const isColor = e.target.value === 'color'
document.querySelectorAll('.color-only').forEach(el=>el.style.display = isColor ? 'block' : 'none')
scheduleApply()
})
})

document.querySelectorAll('.quick-styles').forEach(container=>{
container.querySelectorAll('.quick-style').forEach(btn=>{
btn.addEventListener('click', e=>{
container.querySelectorAll('.quick-style').forEach(b=>b.classList.remove('active'))
btn.classList.add('active')
const preset = btn.getAttribute('data-preset')
applyQuickPreset(currentFilter, preset)
})
})
})

$('canvasSize').addEventListener('input', e=>{
const w=parseInt(e.target.value,10); updateLabel('canvasSize',w)
if(!img){ resizeCanvas(w,w); background(255); return }
const h=Math.max(1, Math.round(img.height*(w/img.width))); resizeCanvas(w,h); scheduleApply()
})

$('fileInput').addEventListener('change', e=>{
const f=e.target.files[0]; if(!f) return
if(f.size > 10 * 1024 * 1024) {
alert('File size exceeds 10MB limit')
return
}
if(!f.type.match(/image\/(jpeg|jpg|png|webp|gif)/)) {
alert('Please upload a valid image file (jpg, png, webp, gif)')
return
}
const r=new FileReader(); $('status').textContent='Loading...'
r.onload=function(ev){
loadImage(ev.target.result, im=>{
img=im
// Reset seed when new image is loaded for consistency
globalSeed = 12345
const w=parseInt($('canvasSize').value||600,10)
const h=Math.max(1, Math.round(img.height*(w/img.width)))
resizeCanvas(w,h); scheduleApply()
$('status').textContent=`Image: ${img.width}x${img.height} → Canvas: ${width}x${height}`
})
}
r.readAsDataURL(f)
})

document.addEventListener('keydown', e=>{
if(e.metaKey||e.ctrlKey){
if(e.key==='o'){ e.preventDefault(); $('fileInput').click() }
else if(e.key==='s'){ e.preventDefault(); exportCanvas() }
}
})

selectFilter('lines')
}

function selectFilter(filter){
currentFilter=filter
glitchData = null // Reset glitch data when filter changes
document.querySelectorAll('.filter-tab').forEach(t=>t.classList.remove('active'))
document.querySelector(`.filter-tab[data-filter="${filter}"]`).classList.add('active')
document.querySelectorAll('.filter-controls').forEach(c=>c.classList.remove('active'))
$('lines-controls').classList.toggle('active', filter==='lines')
$('dots-controls').classList.toggle('active', filter==='dots')
$('pixels-controls').classList.toggle('active', filter==='pixels')
$('dithering-controls').classList.toggle('active', filter==='dithering')
$('ascii-controls').classList.toggle('active', filter==='ascii')
$('glitch-controls').classList.toggle('active', filter==='glitch')

// Always set "Default" as active Quick Style when switching filters
document.querySelectorAll(`.filter-controls#${filter}-controls .quick-style`).forEach(btn=>{
btn.classList.remove('active')
if(btn.getAttribute('data-preset')==='default') {
btn.classList.add('active')
}
})

// Apply the default preset for the selected filter
applyQuickPreset(filter, 'default')

if(filter==='lines' && !linesAngleInit){ $('lineAngle').value='0'; updateLabel('lineAngle','0'); linesAngleInit=true }
if(filter==='dots' && !dotsAngleInit){ $('gridAngle').value='0'; updateLabel('gridAngle','0'); dotsAngleInit=true }
if(filter==='pixels' && !pixelsAngleInit){ $('pixAngle').value='0'; updateLabel('pixAngle','0'); pixelsAngleInit=true }

scheduleApply()
}

// Consistent seeded random for both PNG and SVG
function seededRandom(seed) {
const x = Math.sin(seed++) * 10000
return x - Math.floor(x)
}

function preprocessImage(source){
let g=createGraphics(width,height)
g.background(255); g.image(source,0,0,width,height)
g.loadPixels()
const bp=+$('blackPoint').value|0, wp=+$('whitePoint').value|0
const invertRange = (bp>wp)
const gamma=Math.max(0.01, parseFloat($('gamma').value))
const grainAmt=Math.max(0, parseFloat($('grain').value))

// Use seeded random for grain consistency
let grainSeed = 1000
for(let i=0;i<g.pixels.length;i+=4){
let r=255*Math.pow(g.pixels[i]/255, 1/gamma)
let gg=255*Math.pow(g.pixels[i+1]/255, 1/gamma)
let b=255*Math.pow(g.pixels[i+2]/255, 1/gamma)
let Y=0.2126*r+0.7152*gg+0.0722*b

if(!invertRange){
if(Y<=bp){ r=gg=b=0 }
else if(Y>=wp){ r=gg=b=255 }
else{
let t=(Y-bp)/(wp-bp), val=t*255, factor=(Y>0)?(val/Y):0
r=Math.max(0,Math.min(255,r*factor))
gg=Math.max(0,Math.min(255,gg*factor))
b=Math.max(0,Math.min(255,b*factor))
}
}else{
if(Y>=bp){ r=gg=b=0 }
else if(Y<=wp){ r=gg=b=255 }
else{
let t=(bp-Y)/(bp-wp), val=t*255, factor=(Y>0)?(val/Y):0
r=Math.max(0,Math.min(255,r*factor))
gg=Math.max(0,Math.min(255,gg*factor))
b=Math.max(0,Math.min(255,b*factor))
}
}

if(grainAmt>0){
let n=(seededRandom(grainSeed++)-0.5)*grainAmt*255
r=Math.max(0,Math.min(255,r+n))
gg=Math.max(0,Math.min(255,gg+n))
b=Math.max(0,Math.min(255,b+n))
}
g.pixels[i]=r; g.pixels[i+1]=gg; g.pixels[i+2]=b
}
g.updatePixels()
const blurAmt=parseFloat($('blur').value)
if(blurAmt>0.01) g.filter(BLUR, blurAmt)
return g
}

function lumaAtFn(processed){ processed.loadPixels(); return (x,y)=>{let sx=x|0, sy=y|0; if(sx<0||sx>=width||sy<0||sy>=height) return 0; let i=(sy*width+sx)*4; return (processed.pixels[i]+processed.pixels[i+1]+processed.pixels[i+2])/3 } }
function colorAt(processed,x,y){ let sx=x|0, sy=y|0; if(sx<0||sx>=width||sy<0||sy>=height) return null; let i=(sy*width+sx)*4; return [processed.pixels[i], processed.pixels[i+1], processed.pixels[i+2]] }
function buildKeepFn(processed,T,lightBG){ processed.loadPixels(); return (x,y)=>{let sx=x|0, sy=y|0; if(sx<0||sx>=width||sy<0||sy>=height) return false; let i=(sy*width+sx)*4; let Y=(processed.pixels[i]+processed.pixels[i+1]+processed.pixels[i+2])/3; return lightBG? (Y<=T):(Y>=T) } }

function getMode(){ return (document.querySelector('input[name="globalColorMode"]:checked')||{value:'bw'}).value }
function hueDeg(){ return +$('hue').value }
function invOn(){ return $('invertToggle').checked }
function getColorCount(){ return parseInt($('colorCount').value) || 16 }

function applyFilter(){
if(!img) return
if(!$('showFilter').checked) {
filtered=preprocessImage(img)
image(filtered,0,0)
return
}
filtered=createGraphics(width,height)
let processed=preprocessImage(img)
lastProcessed = processed.get()
if(currentFilter==='lines') applyLines(processed)
else if(currentFilter==='dots') applyDots(processed)
else if(currentFilter==='pixels') applyPixels(processed)
else if(currentFilter==='dithering') applyDither(processed)
else if(currentFilter==='ascii') applyASCII(processed)
else if(currentFilter==='glitch') applyGlitch(processed)
image(filtered,0,0)
}

function applyLines(processed){
const gridType=$('lineGridType').value
const ang=radians(+$('lineAngle').value||0)
const spacing=Math.max(1,+$('lineSpacing').value)
const minThick=Math.max(1,+$('lineMinThick').value)
const maxThick=Math.max(minThick,+$('lineMaxThick').value)
const T=+$('lineThreshold').value|0
const mode=getMode(), hue=hueDeg()
const lightBG=isLightBackground(processed)
const bg=bwBackground(lightBG, invOn())
const fg=255-bg
const colorCount = getColorCount()

filtered.background(bg)

const keepAt=buildKeepFn(processed,T,lightBG)
const lumaAt=lumaAtFn(processed)
const colAt=(x,y)=>colorAt(processed,x,y)

const cx=width/2, cy=height/2
const L=Math.ceil(Math.sqrt(width*width+height*height))+spacing*2
const step=Math.max(1, Math.round(maxThick*1.5))
const cosA=Math.cos(ang), sinA=Math.sin(ang)

for(let gy=-L; gy<=L; gy+=spacing){
for(let gx=-L; gx<=L; gx+=step){
let x0=cx + gx*cosA - gy*sinA
let y0=cy + gx*sinA + gy*cosA
let x1=cx + (gx+step)*cosA - gy*sinA
let y1=cy + (gx+step)*sinA + gy*cosA
if(!keepAt(x0,y0)) continue

let thick = minThick
if(gridType === 'bendary') {
let Y=lumaAt(x0,y0)
let t = lightBG ? (T-Y)/255 : (Y-T)/255
thick = Math.max(minThick, Math.min(maxThick, minThick + t*(maxThick-minThick)))
}
filtered.strokeWeight(thick)

if(mode==='bw'){
filtered.stroke(fg)
}
else if(mode==='grayscale'){
let Y=lumaAt(x0,y0)
if(invOn()) Y=255-Y
filtered.stroke(Y,Y,Y)
}
else{
let rgb=colAt(x0,y0); if(!rgb) continue
if(mode==='color') rgb = quantizeColor(rgb[0],rgb[1],rgb[2],colorCount)
let c=hueRotateRGB(rgb[0],rgb[1],rgb[2],hue); if(invOn()) c=invertRGB(c[0],c[1],c[2])
filtered.stroke(c[0],c[1],c[2])
}
filtered.line(x0,y0,x1,y1)
}
}
}

function applyDots(processed){
const T=+$('threshold').value|0
const minDot=+$('minDotSize').value
const maxDot=Math.max(minDot,+$('maxDotSize').value)
const sp=+$('spacing').value
const gridType=$('dotGridType').value
const ang=radians(+$('gridAngle').value||0)
const noise=+$('dotNoise').value
const mode=getMode(), hue=hueDeg()
const lightBG=isLightBackground(processed)
const bg=bwBackground(lightBG, invOn())
const fg=255-bg
const colorCount = getColorCount()

filtered.background(bg); filtered.noStroke()
const keepAt=buildKeepFn(processed,T,lightBG)
const lumaAt=lumaAtFn(processed)
const colAt=(x,y)=>colorAt(processed,x,y)

const cx=width/2, cy=height/2
const L=Math.ceil(Math.sqrt(width*width+height*height))
const cosA=Math.cos(ang), sinA=Math.sin(ang)
const shape=(document.querySelector('input[name="dotShape"]:checked')||{value:'circle'}).value

// Use seeded random for noise
let noiseSeed = 2000
function drawCell(x,y,size){
let dx = x, dy = y
if(noise > 0) {
dx += (seededRandom(noiseSeed++)-0.5)*noise
dy += (seededRandom(noiseSeed++)-0.5)*noise
}
if(!keepAt(dx,dy)) return
if(mode==='bw'){
filtered.fill(fg)
}
else if(mode==='grayscale'){
let Y=lumaAt(dx,dy)
if(invOn()) Y=255-Y
filtered.fill(Y,Y,Y)
}
else{
let rgb=colAt(dx,dy); if(!rgb) return
if(mode==='color') rgb = quantizeColor(rgb[0],rgb[1],rgb[2],colorCount)
let c=hueRotateRGB(rgb[0],rgb[1],rgb[2],hue); if(invOn()) c=invertRGB(c[0],c[1],c[2]); filtered.fill(c[0],c[1],c[2])
}
if(shape==='circle') filtered.circle(dx,dy,size); else filtered.rect(dx-size/2,dy-size/2,size,size)
}

if(gridType==='hexagonal'){
let row=0
for(let gy=-L; gy<L; gy+=sp*0.866){
for(let gx=-L; gx<L; gx+=sp){
let gz=gx+((row%2)?(sp/2):0)
let x=cx + gz*cosA - gy*sinA
let y=cy + gz*sinA + gy*cosA
let size=minDot
if(gridType==='bendary'){
let Y=lumaAt(x,y);
let t = lightBG ? (T-Y)/255 : (Y-T)/255
size=Math.max(minDot, Math.min(maxDot, minDot + t*(maxDot-minDot)))
}
drawCell(x,y,size)
} row++
}
}else{
for(let gx=-L; gx<L; gx+=sp){
for(let gy=-L; gy<L; gy+=sp){
let x=cx + gx*cosA - gy*sinA
let y=cy + gx*sinA + gy*cosA
let size=minDot
if(gridType==='bendary'){
let Y=lumaAt(x,y);
let t = lightBG ? (T-Y)/255 : (Y-T)/255
size=Math.max(minDot, Math.min(maxDot, minDot + t*(maxDot-minDot)))
}
drawCell(x,y,size)
}
}
}
}

function applyPixels(processed){
const s= +$('squareScale').value
const ang=radians(+$('pixAngle').value||0)
const mosaic=$('pixelMosaic').value
const mode=getMode(), hue=hueDeg()
const lightBG=isLightBackground(processed)
const bg=bwBackground(lightBG, invOn())
const fg=255-bg
const colorCount = getColorCount()
filtered.background(bg); filtered.noStroke()

const keepAt=buildKeepFn(processed,128,lightBG)
const lumaAt=lumaAtFn(processed)
const colAt=(x,y)=>colorAt(processed,x,y)

const cx=width/2, cy=height/2
const L=Math.ceil(Math.sqrt(width*width+height*height))
const cosA=Math.cos(ang), sinA=Math.sin(ang)

if(mosaic === 'triangular') {
for(let gy=-L; gy<L; gy+=s*0.866){
for(let gx=-L; gx<L; gx+=s){
let x=cx + gx*cosA - gy*sinA
let y=cy + gx*sinA + gy*cosA

if(mode==='bw'){
if(!keepAt(x,y)) continue;
filtered.fill(fg)
}
else if(mode==='grayscale'){
let Y=lumaAt(x,y)
if(invOn()) Y=255-Y
filtered.fill(Y,Y,Y)
}
else{
let rgb=colAt(x,y); if(!rgb) continue
if(mode==='color') rgb = quantizeColor(rgb[0],rgb[1],rgb[2],colorCount)
let c=hueRotateRGB(rgb[0],rgb[1],rgb[2],hue); if(invOn()) c=invertRGB(c[0],c[1],c[2]);
filtered.fill(c[0],c[1],c[2])
}

if((Math.floor(gx/s)+Math.floor(gy/(s*0.866)))%2 === 0) {
filtered.triangle(x-s/2, y+s*0.433, x+s/2, y+s*0.433, x, y-s*0.433)
} else {
filtered.triangle(x-s/2, y-s*0.433, x+s/2, y-s*0.433, x, y+s*0.433)
}
}
}
} else if(mosaic === 'hexagon') {
let row=0
for(let gy=-L; gy<L; gy+=s*1.5){
for(let gx=-L; gx<L; gx+=s*1.732){
let gz=gx+((row%2)?(s*0.866):0)
let x=cx + gz*cosA - gy*sinA
let y=cy + gz*sinA + gy*cosA

if(mode==='bw'){
if(!keepAt(x,y)) continue;
filtered.fill(fg)
}
else if(mode==='grayscale'){
let Y=lumaAt(x,y)
if(invOn()) Y=255-Y
filtered.fill(Y,Y,Y)
}
else{
let rgb=colAt(x,y); if(!rgb) continue
if(mode==='color') rgb = quantizeColor(rgb[0],rgb[1],rgb[2],colorCount)
let c=hueRotateRGB(rgb[0],rgb[1],rgb[2],hue); if(invOn()) c=invertRGB(c[0],c[1],c[2]);
filtered.fill(c[0],c[1],c[2])
}

filtered.beginShape()
for(let i=0; i<6; i++) {
let angle = i * Math.PI / 3
filtered.vertex(x + s*0.577*Math.cos(angle), y + s*0.577*Math.sin(angle))
}
filtered.endShape(CLOSE)
}
row++
}
} else {
for(let gx=-L; gx<L; gx+=s){
for(let gy=-L; gy<L; gy+=s){
let x=cx + gx*cosA - gy*sinA
let y=cy + gx*sinA + gy*cosA
if(mode==='bw'){
if(!keepAt(x,y)) continue;
filtered.fill(fg)
}
else if(mode==='grayscale'){
let Y=lumaAt(x,y)
if(invOn()) Y=255-Y
filtered.fill(Y,Y,Y)
}
else{
let rgb=colAt(x,y); if(!rgb) continue
if(mode==='color') rgb = quantizeColor(rgb[0],rgb[1],rgb[2],colorCount)
let c=hueRotateRGB(rgb[0],rgb[1],rgb[2],hue); if(invOn()) c=invertRGB(c[0],c[1],c[2]);
filtered.fill(c[0],c[1],c[2])
}
filtered.rect(x - s/2, y - s/2, s, s)
}
}
}
}

function applyDither(processed){
const s= +$('pixelScale').value
const pat=$('ditherPattern').value
const T= +$('ditherThresh').value
const mode=getMode(), hue=hueDeg()
const lightBG=isLightBackground(processed)
const bg=bwBackground(lightBG, invOn())
const fg=255-bg
const colorCount = getColorCount()

let gray=processed.get(); gray.filter(GRAY); gray.loadPixels()

// Use seeded random for consistent dithering
let ditherSeed = 3000
if(pat==='floyd'){
for(let y=0;y<height;y++){
for(let x=0;x<width;x++){
const i=(y*width+x)*4, old=gray.pixels[i], np=old>T?255:0, err=old-np
gray.pixels[i]=gray.pixels[i+1]=gray.pixels[i+2]=np
if(x<width-1) gray.pixels[i+4]+=err*7/16
if(x>0&&y<height-1) gray.pixels[i+width*4-4]+=err*3/16
if(y<height-1) gray.pixels[i+width*4]+=err*5/16
if(x<width-1&&y<height-1) gray.pixels[i+width*4+4]+=err*1/16
}
}
gray.updatePixels()
}else if(pat==='atkinson'){
for(let y=0;y<height;y++){
for(let x=0;x<width;x++){
const i=(y*width+x)*4, old=gray.pixels[i], np=old>T?255:0, err=(old-np)/8
gray.pixels[i]=gray.pixels[i+1]=gray.pixels[i+2]=np
function add(dx,dy){let X=x+dx,Y=y+dy;if(X>=0&&X<width&&Y>=0&&Y<height){let j=((Y*width)+X)*4; gray.pixels[j]+=err; gray.pixels[j+1]+=err; gray.pixels[j+2]+=err}}
add(1,0);add(2,0);add(-1,1);add(0,1);add(1,1);add(0,2)
}
}
gray.updatePixels()
}else if(pat==='bayer'){
const M=[[15,7,13,5],[3,11,1,9],[12,4,14,6],[0,8,2,10]]
for(let y=0;y<height;y++){
for(let x=0;x<width;x++){
const i=(y*width+x)*4, v=gray.pixels[i], m=(M[y&3][x&3]/16)*255
gray.pixels[i]=gray.pixels[i+1]=gray.pixels[i+2]=(v - m) > (T-128) ? 255 : 0
}
}
gray.updatePixels()
}else{
for(let i=0;i<gray.pixels.length;i+=4){
let v=gray.pixels[i], rnd=seededRandom(ditherSeed++)*255
gray.pixels[i]=gray.pixels[i+1]=gray.pixels[i+2]=(v + rnd*0.5) > T ? 255 : 0
}
gray.updatePixels()
}

filtered.background(bg); filtered.noStroke()
let color=processed.get(); color.loadPixels()

for(let y=0;y<height;y+=s){
for(let x=0;x<width;x+=s){
const i=(y*width+x)*4, on=gray.pixels[i]>128
if(mode==='bw'){
if(on){ filtered.fill(255-bg); filtered.rect(x,y,s,s) }
}
else if(mode==='grayscale'){
if(on) {
let Y = gray.pixels[i]
if(invOn()) Y=255-Y
filtered.fill(Y,Y,Y); filtered.rect(x,y,s,s)
}
}
else if(on){
let r=color.pixels[i], g=color.pixels[i+1], b=color.pixels[i+2]
if(mode==='color') [r,g,b] = quantizeColor(r,g,b,colorCount)
let c=hueRotateRGB(r,g,b,hue); if(invOn()) c=invertRGB(c[0],c[1],c[2])
filtered.fill(c[0],c[1],c[2]); filtered.rect(x,y,s,s)
}
}
}
}

// ASCII Gradients
const ASCII_GRADIENTS={
"Alphabetic":"@WM*#NQ0OZmwqpdbkhao*xfjtr/|()1{}[]?-_+~<>i!lI;:,\"^`'. ",
"Alphanumeric":"@*#%*+=-:. 0123456789",
"Arrow":"@*#%*+=-:. → ↘ ↙ ↰ ↱ ↲ ↳ ",
"Code Page 437":"@$B%8&WM*#*oahkbdpqwmZO0QLCJUYXzcvunxrjft/\\|()1{}[]?-_+~<>i!lI;:,\"^`'. ",
"Extended High":"@*#&%B8GCLft1i;:,. ",
"Gray Scale":"@*#%*+=-:. ",
"Minimalist":"@*#*+=-:. ",
"Math Symbols":"@*#%★ ≈ ≡ − ·",
"Normal":"@*#%*+=-:. ",
"Numerical":"@*#%*+=-:. 0123456789",
"Max":"█ ▓ ▒ ░ ",
"Dollar Sign":"$",
"Genetic Code":"GAACTGGACGTGCCGTTTCTCTGCGAAGAACACCTCGAGCTGTAGCGTTGTTGCGCTGCCTAGATGCAGTGTTGCTCATATCACATTTGCTTCAACGACT",
"Cross":"+-*#. ",
"Python":"def class import return if else for while try except print self True False None in not and or "
}

function applyASCII(processed){
if(asciiTimer) clearTimeout(asciiTimer);
asciiTimer=setTimeout(()=>renderASCII(processed), 80)
}

function renderASCII(processed){
const cols= Math.max(10, Math.min(+$('asciiChars').value, Math.floor(width/3)))
const scaleMul= +$('asciiScale').value
const spacingX= +$('asciiSpacingX').value/100
const spacingY= +$('asciiSpacingY').value/100
const brightMul= +$('asciiBright').value/100
const contrast= +$('asciiContrast').value/100
const sharp= +$('asciiSharp').value|0
const threshing= +$('asciiThresh').value
const edgeLevel= +$('asciiEdge').value|0
const selectedFont = $('asciiFont').value || 'Courier, Lucida Console, monospace'
const mode=getMode(), hue=hueDeg()
const lightBG=isLightBackground(processed)
const bg=bwBackground(lightBG, invOn())
const fg=255-bg
const colorCount = getColorCount()

let grad = ASCII_GRADIENTS[$('asciiGradient').value] || ASCII_GRADIENTS["Normal"]

// Handle single character gradients like Dollar Sign
const isSingleChar = grad.length === 1

let base=width/cols
let rows=Math.max(1, Math.floor(height/(base*(1+spacingY))))
const ASCII_MAX=8000
rows=Math.min(rows, Math.max(1, Math.floor(ASCII_MAX/cols)))

const stepX=base*(1+spacingX), stepY=height/rows
filtered=createGraphics(width,height)
filtered.background(bg); filtered.noStroke()
filtered.textAlign(CENTER,CENTER)
filtered.textFont(selectedFont.split(',')[0])
filtered.textSize(Math.min(stepX,stepY)*0.8*scaleMul)

let samp=createGraphics(cols, rows)
samp.image(processed, 0,0, cols, rows)
// Apply edge detection
if(edgeLevel > 1) {
for(let k=0;k<edgeLevel-1;k++) samp.filter(DILATE)
}
// Apply sharpness
for(let k=0;k<sharp;k++) samp.filter(ERODE)
samp.loadPixels()

const Tbase=Math.max(0, Math.min(255, 128 + (threshing - 100)))
const shouldInvertLogic = !lightBG

for(let y=0;y<rows;y++){
for(let x=0;x<cols;x++){
const i=(y*cols+x)*4
let r=samp.pixels[i], g=samp.pixels[i+1], b=samp.pixels[i+2]
let Y=(0.2126*r+0.7152*g+0.0722*b);
Y=((Y-128)*(1+contrast)+128);
Y=Math.max(0,Math.min(255,Y*brightMul))

const keep = shouldInvertLogic ? (Y>=Tbase) : (Y<=Tbase)
if(!keep) continue

// For single character gradients, always use that character
const ch = isSingleChar ? grad : grad[Math.max(0,Math.min(grad.length-1, shouldInvertLogic ? Math.round((Y/255)*(grad.length-1)) : Math.round((1-Y/255)*(grad.length-1))))]
const px = Math.floor(x*stepX + stepX/2)
const py = Math.floor(y*stepY + stepY/2)

if(mode==='bw'){
filtered.fill(fg)
}
else if(mode==='grayscale'){
let gray = Y
if(invOn()) gray=255-gray
filtered.fill(gray,gray,gray)
}
else{
if(mode==='color') [r,g,b] = quantizeColor(r,g,b,colorCount)
let c=hueRotateRGB(r,g,b,hue);
if(invOn()) c=invertRGB(c[0],c[1],c[2]);
filtered.fill(c[0],c[1],c[2])
}
filtered.text(ch, px, py)
}
}
image(filtered,0,0)
}

// Improved glitch data generation with better intensity scaling
function generateGlitchData(processed, intensity, pixelSize, shiftAmount, colorSep, scanLines, mode, hue, lightBG, bg, colorCount){
processed.loadPixels()

// Use fixed seed for consistency
let rngSeed = globalSeed

function localRandom() {
rngSeed = (rngSeed * 9301 + 49297) % 233280
return rngSeed / 233280
}

// Scale pixel size based on intensity - smaller pixels at higher intensity
const effectivePixelSize = Math.max(1, Math.round(pixelSize * (1 - intensity * 0.5)))

// Generate base pixels
let pixels = []
for(let y=0; y<height; y+=effectivePixelSize){
for(let x=0; x<width; x+=effectivePixelSize){
const i = Math.min((y*width+x)*4, processed.pixels.length-4)
let r=processed.pixels[i], g=processed.pixels[i+1], b=processed.pixels[i+2]

if(mode==='bw'){
let Y=(r+g+b)/3
let pixColor = Y>128 ? (255-bg) : bg
pixels.push({
x:x, y:y, size:effectivePixelSize,
r: pixColor, g: pixColor, b: pixColor,
color: rgbToHex(pixColor, pixColor, pixColor)
})
} else if(mode==='grayscale'){
let Y=(r+g+b)/3
if(invOn()) Y=255-Y
pixels.push({
x:x, y:y, size:effectivePixelSize,
r:Y, g:Y, b:Y,
color:rgbToHex(Y,Y,Y)
})
} else {
if(mode==='color') [r,g,b] = quantizeColor(r,g,b,colorCount)
let c=hueRotateRGB(r,g,b,hue)
if(invOn()) c=invertRGB(c[0],c[1],c[2])
pixels.push({
x:x, y:y, size:effectivePixelSize,
r:c[0], g:c[1], b:c[2],
color:rgbToHex(c[0],c[1],c[2])
})
}
}
}

// Apply glitch effects with consistent random
let glitchLines = Math.floor(intensity * 30)
for(let i=0; i<glitchLines; i++){
const startY = Math.floor(localRandom() * (height-10))
const shift = Math.floor((localRandom()-0.5)*shiftAmount*2)
const h = Math.floor(localRandom()*8+2)

for(let p of pixels){
if(p.y >= startY && p.y <= startY + h){
p.x += shift
}
}
}

// Add more varied noise blocks at higher intensity
let noiseBlocks = Math.floor(intensity*20)
for(let i=0; i<noiseBlocks; i++){
const x = Math.floor(localRandom()*width)
const y = Math.floor(localRandom()*height)
// Smaller blocks at higher intensity
const maxBlockSize = Math.max(effectivePixelSize, Math.round(pixelSize * (2 - intensity)))
const w = Math.floor(localRandom()*maxBlockSize+effectivePixelSize)
const h = Math.floor(localRandom()*maxBlockSize+effectivePixelSize)

if(mode==='bw'){
let noiseColor = localRandom()>0.5 ? 255 : 0
pixels.push({
x:x, y:y, size:w,
r:noiseColor, g:noiseColor, b:noiseColor,
color: rgbToHex(noiseColor,noiseColor,noiseColor),
isNoise: true, noiseH: h
})
} else if(mode==='grayscale'){
let gray = Math.floor(localRandom()*255)
pixels.push({
x:x, y:y, size:w,
r:gray, g:gray, b:gray,
color:rgbToHex(gray,gray,gray),
isNoise: true, noiseH: h
})
} else {
let nr = Math.floor(localRandom()*255)
let ng = Math.floor(localRandom()*255)
let nb = Math.floor(localRandom()*255)
if(mode==='color') [nr,ng,nb] = quantizeColor(nr,ng,nb,colorCount)
pixels.push({
x:x, y:y, size:w,
r:nr, g:ng, b:nb,
color:rgbToHex(nr,ng,nb),
isNoise: true, noiseH: h
})
}
}

// Add scan lines data
if(scanLines > 0){
for(let y=0; y<height; y+=Math.max(2, 11-scanLines)){
pixels.push({
x:0, y:y, 
size: width,
r:0, g:0, b:0,
color: '#000000',
isScanLine: true,
scanOpacity: scanLines * 0.03
})
}
}

return pixels
}

function applyGlitch(processed){
const intensity = +$('glitchIntensity').value / 100
const pixelSize = Math.max(1, +$('glitchPixel').value)
const shiftAmount = +$('glitchShift').value
const colorSep = +$('glitchColorSep').value
const scanLines = +$('glitchScan').value
const mode=getMode(), hue=hueDeg()
const lightBG=isLightBackground(processed)
const bg=bwBackground(lightBG, invOn())
const colorCount = getColorCount()

// Generate consistent glitch data
glitchData = generateGlitchData(processed, intensity, pixelSize, shiftAmount, colorSep, scanLines, mode, hue, lightBG, bg, colorCount)

filtered.background(bg)
filtered.noStroke()

// Render glitch data to canvas
for(let p of glitchData){
if(p.isScanLine){
// Draw scan lines
filtered.fill(0, 0, 0, p.scanOpacity * 255)
filtered.rect(p.x, p.y, p.size, 1)
} else if(p.isNoise){
// Draw noise blocks with height
filtered.fill(p.r, p.g, p.b)
for(let dy=0; dy<p.noiseH && p.y+dy<height; dy++){
filtered.rect(p.x, p.y+dy, p.size, 1)
}
} else {
filtered.fill(p.r, p.g, p.b)
filtered.rect(p.x, p.y, p.size, p.size)
}
}
}

function svgHeader(w,h){ return '<?xml version="1.0" encoding="UTF-8"?>'+'<svg xmlns="http://www.w3.org/2000/svg" width="'+w+'" height="'+h+'" viewBox="0 0 '+w+' '+h+'" shape-rendering="crispEdges">' }
function svgFooter(){ return '</svg>' }

function buildSVG(){
if(!lastProcessed){ return null }
const mode=getMode(), hue=hueDeg(), inv=$('invertToggle').checked
const processed=lastProcessed.get()
const lightBG=isLightBackground(processed)
const bg=bwBackground(lightBG, inv)
const fg=255-bg
const colorCount = getColorCount()
let svg = svgHeader(width,height)
svg += '<rect width="100%" height="100%" fill="'+(bg===255?'#ffffff':'#000000')+'"/>'

const lumaAt=lumaAtFn(processed)
const colAt=(x,y)=>colorAt(processed,x,y)
const keepAtT = (T)=>buildKeepFn(processed,T,lightBG)

function fillColorAt(x,y){
if(mode==='bw') return (fg===255?'#ffffff':'#000000')
if(mode==='grayscale'){
let Y=lumaAt(x,y)
if(inv) Y=255-Y
return rgbToHex(Y,Y,Y)
}
let rgb=colAt(x,y); if(!rgb) return null
if(mode==='color') rgb = quantizeColor(rgb[0],rgb[1],rgb[2],colorCount)
let c=hueRotateRGB(rgb[0],rgb[1],rgb[2],hue); if(inv) c=invertRGB(c[0],c[1],c[2])
return rgbToHex(c[0],c[1],c[2])
}

if(currentFilter==='lines'){
const gridType=$('lineGridType').value
const ang=radians(+$('lineAngle').value||0)
const spacing=Math.max(1,+$('lineSpacing').value)
const minThick=Math.max(1,+$('lineMinThick').value)
const maxThick=Math.max(minThick,+$('lineMaxThick').value)
const T=+$('lineThreshold').value|0
const keepAt=keepAtT(T)
const cx=width/2, cy=height/2
const L=Math.ceil(Math.sqrt(width*width+height*height))+spacing*2
const step=Math.max(1, Math.round(maxThick*1.5))
const cosA=Math.cos(ang), sinA=Math.sin(ang)
let lines=[]
for(let gy=-L; gy<=L; gy+=spacing){
for(let gx=-L; gx<=L; gx+=step){
let x0=cx + gx*cosA - gy*sinA
let y0=cy + gx*sinA + gy*cosA
let x1=cx + (gx+step)*cosA - gy*sinA
let y1=cy + (gx+step)*sinA + gy*cosA
if(!keepAt(x0,y0)) continue
let thick = minThick
if(gridType === 'bendary') {
let Y=lumaAt(x0,y0)
let t = lightBG ? (T-Y)/255 : (Y-T)/255
thick = Math.max(minThick, Math.min(maxThick, minThick + t*(maxThick-minThick)))
}
const col=fillColorAt(x0,y0); if(!col) continue
lines.push('<line x1="'+x0.toFixed(2)+'" y1="'+y0.toFixed(2)+'" x2="'+x1.toFixed(2)+'" y2="'+y1.toFixed(2)+'" stroke="'+col+'" stroke-width="'+thick+'" stroke-linecap="butt"/>')
}
}
svg += lines.join('')
}
else if(currentFilter==='dots'){
const T=+$('threshold').value|0
const minDot=+$('minDotSize').value
const maxDot=Math.max(minDot,+$('maxDotSize').value)
const sp=+$('spacing').value
const gridType=$('dotGridType').value
const ang=radians(+$('gridAngle').value||0)
const noise=+$('dotNoise').value
const keepAt=keepAtT(T)
const cx=width/2, cy=height/2
const L=Math.ceil(Math.sqrt(width*width+height*height))
const cosA=Math.cos(ang), sinA=Math.sin(ang)
const shape=(document.querySelector('input[name="dotShape"]:checked')||{value:'circle'}).value
let elts=[]
// Use seeded random for consistent noise in SVG
let noiseSeed = 2000
function addCell(x,y,size){
let dx = x, dy = y
if(noise > 0) {
dx += (seededRandom(noiseSeed++)-0.5)*noise
dy += (seededRandom(noiseSeed++)-0.5)*noise
}
if(!keepAt(dx,dy)) return
const col=fillColorAt(dx,dy); if(!col) return
if(shape==='circle') elts.push('<circle cx="'+dx.toFixed(2)+'" cy="'+dy.toFixed(2)+'" r="'+(size/2).toFixed(2)+'" fill="'+col+'"/>')
else elts.push('<rect x="'+(dx-size/2).toFixed(2)+'" y="'+(dy-size/2).toFixed(2)+'" width="'+size.toFixed(2)+'" height="'+size.toFixed(2)+'" fill="'+col+'"/>')
}
if(gridType==='hexagonal'){
let row=0
for(let gy=-L; gy<L; gy+=sp*0.866){
for(let gx=-L; gx<L; gx+=sp){
let gz=gx+((row%2)?(sp/2):0)
let x=cx + gz*cosA - gy*sinA
let y=cy + gz*sinA + gy*cosA
let size=minDot
if(gridType==='bendary'){
let Y=lumaAt(x,y)
let t = lightBG ? (T-Y)/255 : (Y-T)/255
size=Math.max(minDot, Math.min(maxDot, minDot + t*(maxDot-minDot)))
}
addCell(x,y,size)
} row++
}
}else{
for(let gx=-L; gx<L; gx+=sp){
for(let gy=-L; gy<L; gy+=sp){
let x=cx + gx*cosA - gy*sinA
let y=cy + gx*sinA + gy*cosA
let size=minDot
if(gridType==='bendary'){
let Y=lumaAt(x,y)
let t = lightBG ? (T-Y)/255 : (Y-T)/255
size=Math.max(minDot, Math.min(maxDot, minDot + t*(maxDot-minDot)))
}
addCell(x,y,size)
}
}
}
svg += elts.join('')
}
else if(currentFilter==='pixels'){
const s= +$('squareScale').value
const ang=radians(+$('pixAngle').value||0)
const mosaic=$('pixelMosaic').value
const cx=width/2, cy=height/2
const L=Math.ceil(Math.sqrt(width*width+height*height))
const cosA=Math.cos(ang), sinA=Math.sin(ang)
const keepAt=buildKeepFn(processed,128,lightBG)
let shapes=[]

if(mosaic === 'triangular') {
for(let gy=-L; gy<L; gy+=s*0.866){
for(let gx=-L; gx<L; gx+=s){
let x=cx + gx*cosA - gy*sinA
let y=cy + gx*sinA + gy*cosA
// Use color at the triangle center for better sampling
const col=fillColorAt(x,y); if(!col) continue
if((Math.floor(gx/s)+Math.floor(gy/(s*0.866)))%2 === 0) {
shapes.push('<polygon points="'+(x-s/2)+','+(y+s*0.433)+' '+(x+s/2)+','+(y+s*0.433)+' '+x+','+(y-s*0.433)+'" fill="'+col+'"/>')
} else {
shapes.push('<polygon points="'+(x-s/2)+','+(y-s*0.433)+' '+(x+s/2)+','+(y-s*0.433)+' '+x+','+(y+s*0.433)+'" fill="'+col+'"/>')
}
}
}
} else if(mosaic === 'hexagon') {
let row=0
for(let gy=-L; gy<L; gy+=s*1.5){
for(let gx=-L; gx<L; gx+=s*1.732){
let gz=gx+((row%2)?(s*0.866):0)
let x=cx + gz*cosA - gy*sinA
let y=cy + gz*sinA + gy*cosA
// Use color at the hexagon center for better sampling
const col=fillColorAt(x,y); if(!col) continue
let points = []
for(let i=0; i<6; i++) {
let angle = i * Math.PI / 3
points.push((x + s*0.577*Math.cos(angle))+','+(y + s*0.577*Math.sin(angle)))
}
shapes.push('<polygon points="'+points.join(' ')+'" fill="'+col+'"/>')
}
row++
}
} else {
for(let gx=-L; gx<L; gx+=s){
for(let gy=-L; gy<L; gy+=s){
let x=cx + gx*cosA - gy*sinA
let y=cy + gx*sinA + gy*cosA

if(mode==='bw'){ 
if(!keepAt(x,y)) continue
shapes.push('<rect x="'+(x-s/2).toFixed(2)+'" y="'+(y-s/2).toFixed(2)+'" width="'+s+'" height="'+s+'" fill="'+((255-bwBackground(lightBG, inv))===255?'#ffffff':'#000000')+'"/>') 
}
else{ 
const col=fillColorAt(x,y); if(!col) continue; 
shapes.push('<rect x="'+(x-s/2).toFixed(2)+'" y="'+(y-s/2).toFixed(2)+'" width="'+s+'" height="'+s+'" fill="'+col+'"/>') 
}
}
}
}
svg += shapes.join('')
}
else if(currentFilter==='dithering'){
const s= +$('pixelScale').value
const pat=$('ditherPattern').value
const T= +$('ditherThresh').value
const fgHex = ( (255-bwBackground(lightBG, inv))===255 ? '#ffffff' : '#000000' )

let gray=processed.get(); gray.filter(GRAY); gray.loadPixels()
// Use seeded random for consistent dithering
let ditherSeed = 3000
if(pat==='floyd'){
for(let y=0;y<height;y++){
for(let x=0;x<width;x++){
const i=(y*width+x)*4, old=gray.pixels[i], np=old>T?255:0, err=old-np
gray.pixels[i]=gray.pixels[i+1]=gray.pixels[i+2]=np
if(x<width-1) gray.pixels[i+4]+=err*7/16
if(x>0&&y<height-1) gray.pixels[i+width*4-4]+=err*3/16
if(y<height-1) gray.pixels[i+width*4]+=err*5/16
if(x<width-1&&y<height-1) gray.pixels[i+width*4+4]+=err*1/16
}
}
gray.updatePixels()
}else if(pat==='atkinson'){
for(let y=0;y<height;y++){
for(let x=0;x<width;x++){
const i=(y*width+x)*4, old=gray.pixels[i], np=old>T?255:0, err=(old-np)/8
gray.pixels[i]=gray.pixels[i+1]=gray.pixels[i+2]=np
function add(dx,dy){let X=x+dx,Y=y+dy;if(X>=0&&X<width&&Y>=0&&Y<height){let j=((Y*width)+X)*4; gray.pixels[j]+=err; gray.pixels[j+1]+=err; gray.pixels[j+2]+=err}}
add(1,0);add(2,0);add(-1,1);add(0,1);add(1,1);add(0,2)
}
}
gray.updatePixels()
}else if(pat==='bayer'){
const M=[[15,7,13,5],[3,11,1,9],[12,4,14,6],[0,8,2,10]]
for(let y=0;y<height;y++){
for(let x=0;x<width;x++){
const i=(y*width+x)*4, v=gray.pixels[i], m=(M[y&3][x&3]/16)*255
gray.pixels[i]=gray.pixels[i+1]=gray.pixels[i+2]=(v - m) > (T-128) ? 255 : 0
}
}
gray.updatePixels()
}else{
for(let i=0;i<gray.pixels.length;i+=4){
let v=gray.pixels[i], rnd=seededRandom(ditherSeed++)*255
gray.pixels[i]=gray.pixels[i+1]=gray.pixels[i+2]=(v + rnd*0.5) > T ? 255 : 0
}
gray.updatePixels()
}
let color=processed.get(); color.loadPixels()
let rects=[]
for(let y=0;y<height;y+=s){
for(let x=0;x<width;x+=s){
const i=(y*width+x)*4, on=gray.pixels[i]>128
if(!on) continue
if(mode==='bw'){ rects.push('<rect x="'+x+'" y="'+y+'" width="'+s+'" height="'+s+'" fill="'+fgHex+'"/>') }
else if(mode==='grayscale'){
let Y = gray.pixels[i]
if(inv) Y=255-Y
rects.push('<rect x="'+x+'" y="'+y+'" width="'+s+'" height="'+s+'" fill="'+rgbToHex(Y,Y,Y)+'"/>')
}
else{
let r=color.pixels[i], g=color.pixels[i+1], b=color.pixels[i+2]
if(mode==='color') [r,g,b] = quantizeColor(r,g,b,colorCount)
let c=hueRotateRGB(r,g,b,hue); if(inv) c=invertRGB(c[0],c[1],c[2])
rects.push('<rect x="'+x+'" y="'+y+'" width="'+s+'" height="'+s+'" fill="'+rgbToHex(c[0],c[1],c[2])+'"/>')
}
}
}
svg += rects.join('')
}
else if(currentFilter==='ascii'){
const cols= Math.max(10, Math.min(+$('asciiChars').value, Math.floor(width/3)))
const scaleMul= +$('asciiScale').value
const spacingX= +$('asciiSpacingX').value/100
const spacingY= +$('asciiSpacingY').value/100
const brightMul= +$('asciiBright').value/100
const contrast= +$('asciiContrast').value/100
const sharp= +$('asciiSharp').value|0
const threshing= +$('asciiThresh').value
const edgeLevel= +$('asciiEdge').value|0
const selectedFont = $('asciiFont').value || 'Courier, Lucida Console, monospace'

let grad = ASCII_GRADIENTS[$('asciiGradient').value] || ASCII_GRADIENTS["Normal"]

// Handle single character gradients like Dollar Sign
const isSingleChar = grad.length === 1

let base=width/cols
let rows=Math.max(1, Math.floor(height/(base*(1+spacingY))))
const ASCII_MAX=8000
rows=Math.min(rows, Math.max(1, Math.floor(ASCII_MAX/cols)))
const stepX=base*(1+spacingX), stepY=height/rows
const fontPx = Math.min(stepX,stepY)*0.8*scaleMul

let samp=createGraphics(cols, rows)
samp.image(lastProcessed, 0,0, cols, rows)
// Apply edge detection
if(edgeLevel > 1) {
for(let k=0;k<edgeLevel-1;k++) samp.filter(DILATE)
}
// Apply sharpness
for(let k=0;k<sharp;k++) samp.filter(ERODE)
samp.loadPixels()

const Tbase=Math.max(0, Math.min(255, 128 + (threshing - 100)))
const shouldInvertLogic = !isLightBackground(lastProcessed)

// Get the first font from the fallback list
const fontName = selectedFont.split(',')[0].trim()

for(let y=0;y<rows;y++){
for(let x=0;x<cols;x++){
const i=(y*cols+x)*4
let r=samp.pixels[i], g=samp.pixels[i+1], b=samp.pixels[i+2]
let Y=(0.2126*r+0.7152*g+0.0722*b); Y=((Y-128)*(1+contrast)+128); Y=Math.max(0,Math.min(255,Y*brightMul))
const keep = shouldInvertLogic ? (Y>=Tbase) : (Y<=Tbase)
if(!keep) continue

// For single character gradients, always use that character
const ch = isSingleChar ? grad : grad[Math.max(0,Math.min(grad.length-1, shouldInvertLogic ? Math.round((Y/255)*(grad.length-1)) : Math.round((1-Y/255)*(grad.length-1))))]

const px = x*stepX + stepX/2
const py = y*stepY + stepY/2

let fill = ( (255-bwBackground(isLightBackground(lastProcessed), inv))===255 ? '#ffffff' : '#000000' )
if(mode==='grayscale'){
let gray = Y
if(inv) gray=255-gray
fill=rgbToHex(gray,gray,gray)
}
else if(mode==='color'){
if(mode==='color') [r,g,b] = quantizeColor(r,g,b,colorCount)
let c=hueRotateRGB(r,g,b,hue); if(inv) c=invertRGB(c[0],c[1],c[2])
fill=rgbToHex(c[0],c[1],c[2])
}

// Use native SVG text element without web fonts
svg += '<text x="'+px.toFixed(2)+'" y="'+py.toFixed(2)+'" fill="'+fill+'" font-family="'+fontName+'" font-size="'+fontPx.toFixed(2)+'" text-anchor="middle" dominant-baseline="middle">'+ch.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;')+'</text>'
}
}
}
else if(currentFilter==='glitch'){
if(!glitchData) {
// Generate glitch data if not available
const intensity = +$('glitchIntensity').value / 100
const pixelSize = Math.max(1, +$('glitchPixel').value)
const shiftAmount = +$('glitchShift').value
const colorSep = +$('glitchColorSep').value
const scanLines = +$('glitchScan').value
glitchData = generateGlitchData(processed, intensity, pixelSize, shiftAmount, colorSep, scanLines, mode, hue, lightBG, bg, colorCount)
}

// Use the same glitch data for SVG export
for(let p of glitchData){
if(p.isScanLine){
// Draw scan lines with opacity
svg += '<rect x="'+p.x+'" y="'+p.y+'" width="'+p.size+'" height="1" fill="#000000" opacity="'+p.scanOpacity+'"/>'
} else if(p.isNoise){
// Draw noise blocks with height
for(let dy=0; dy<p.noiseH && p.y+dy<height; dy++){
svg += '<rect x="'+p.x+'" y="'+(p.y+dy)+'" width="'+p.size+'" height="1" fill="'+p.color+'"/>'
}
} else {
svg += '<rect x="'+p.x+'" y="'+p.y+'" width="'+p.size+'" height="'+p.size+'" fill="'+p.color+'"/>'
}
}
}

svg += svgFooter()
return svg
}

function downloadText(name, text, type){ const blob=new Blob([text],{type:type||'text/plain'}); const url=URL.createObjectURL(blob); const a=document.createElement('a'); a.href=url; a.download=name; document.body.appendChild(a); a.click(); setTimeout(()=>{URL.revokeObjectURL(url); a.remove()},0) }

function exportCanvas(){
if(!img){ alert('No image'); return }
const fmt=(document.querySelector('input[name="format"]:checked')||{}).value||'png'
const ts=new Date().toISOString().replace(/[:T]/g,'-').split('.')[0]
const base='Halftone_Beta-'+currentFilter+'-'+ts

if(fmt==='png'){
save(filtered, base+'.png'); setStatus('Exported PNG'); return
}
const svg = buildSVG()
if(!svg){ alert('Nothing to export'); return }
downloadText(base+'.svg', svg, 'image/svg+xml'); setStatus('Exported SVG')
}
document.getElementById('exportBtn').addEventListener('click', exportCanvas)
</script>
</body>
</html>
"""

@app.route("/")
def index():
    return render_template_string(HTML)

@app.route("/assets/<path:filename>")
def assets(filename):
    return send_from_directory(ASSETS_DIR, filename)

@app.route("/favicon.ico")
def favicon():
    return send_from_directory(ASSETS_DIR, "Icon_HalftoneBeta_256p.png", mimetype="image/png")

def open_browser(url):
    try: webbrowser.open_new(url)
    except: pass

if __name__=="__main__":
    port=int(os.environ.get("PORT") or 5000)
    host="0.0.0.0"
    url=f"http://127.0.0.1:{port}"
    print("🎨 Halftone_Beta starting...")
    print(f"🌐 Open {url}")
    threading.Thread(target=open_browser, args=(url,), daemon=True).start()
    app.run(host=host, port=port, debug=False, use_reloader=False)
