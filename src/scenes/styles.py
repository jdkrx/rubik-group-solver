import py5
from py5ui import *
from pathlib import Path
import json
fontsize = 20 # tamaño de la letra en el menu
width = 800
height = 600

fontsize = 20

color_fondo_pantalla_cubo = py5.color(217, 244, 164)#este es el color default
config_barmenu1 = (
    py5.color(57, 40, 51), # Color relleno sin clickear
    py5.color(171, 65, 108), # Color relleno durante click
    py5.color(102, 60, 77), # Color relleno mouse encima
    py5.color(255), # Color texto
    py5.color(40, 40, 55),   # Color trazo
    1, # Grosor trazo (px)
    0  # Radio borde (px)
)

config_barmenu2 = ( # Menus internos
    py5.color(57, 40, 51), # Color relleno sin clickear
    py5.color(171, 65, 108), # Color relleno durante click
    py5.color(102, 60, 77), # Color relleno mouse encima
    py5.color(255), # Color texto
    py5.color(40, 40, 55),   # Color trazo
    1, # Grosor trazo (px)
    0  # Radio borde (px)
)

config_boton_inicio = ( # Boton del inicio
    py5.color(255, 118, 162), # Color relleno sin clickear
    py5.color(255, 118, 162), # Color relleno durante click
    py5.color(255, 118, 162), # Color relleno mouse encima
    py5.color(0), # Color texto
    py5.color(0),   # Color trazo
    1, # Grosor trazo (px)
    12  # Radio borde (px)
)
config_botones_principal = ( # Botones en la escena principal
    py5.color(255, 167, 155), # Color relleno sin clickear
    py5.color(255, 167, 155), # Color relleno durante click
    py5.color(255, 118, 162), # Color relleno mouse encima
    py5.color(0), # Color texto
    py5.color(57, 40, 51),   # Color trazo
    1, # Grosor trazo (px)
    12  # Radio borde (px)
)

config_barra = (
    py5.color(57, 40, 51), # Color relleno 
    py5.color(57, 40, 51),   # Color trazo
    1, # Grosor trazo (px)
)

def funcionvacia():
    pass
CONFIG_DEFAULT = {
    "background-color-inicio": {
        "r": 255,
        "g": 206,
        "b": 237
    },
    "background-color-principal": {
        "r": 217,
        "g": 244,
        "b": 164
    },
    "cube-color-scheme": {
        "U": {"r": 255, "g": 255, "b": 255},
        "L": {"r": 255, "g": 128, "b": 0},
        "F": {"r": 0,   "g": 255, "b": 0},
        "R": {"r": 255, "g": 0,   "b": 0},
        "B": {"r": 0,   "g": 0,   "b": 255},
        "D": {"r": 255, "g": 255, "b": 0}
    },
    "cube-step-speed": 2.7
}
class configfile:
    def __init__(self):
        self.colorconfig = {}
        self.bgcolorinicio = py5.color(255, 206, 237)
        self.bgcolorcubo = py5.color(217, 244, 164)
        self.palette = {
            "U": py5.color(255, 255, 255),
            "L": py5.color(255, 128, 0),
            "F": py5.color(0,255,0),
            "R": py5.color(255, 0, 0),
            "B": py5.color(0, 0, 255),
            "D": py5.color(255, 255, 0)
        }
        self.cubestep = 2.5
    def setcolors(self):
        bgcolorinicio = self.colorconfig["background-color-inicio"]
        self.bgcolorinicio = py5.color(bgcolorinicio["r"], bgcolorinicio["g"], bgcolorinicio["b"])
        
        bgcolorcubo = self.colorconfig["background-color-principal"]
        self.bgcolorcubo = py5.color(bgcolorcubo["r"], bgcolorcubo["g"], bgcolorcubo["b"])

        palette = self.colorconfig["cube-color-scheme"]
        self.palette = {
            "U": py5.color(palette["U"]["r"], palette["U"]["g"], palette["U"]["b"]),
            "L": py5.color(palette["L"]["r"], palette["L"]["g"], palette["L"]["b"]),
            "F": py5.color(palette["F"]["r"], palette["F"]["g"], palette["F"]["b"]),
            "R": py5.color(palette["R"]["r"], palette["R"]["g"], palette["R"]["b"]),
            "B": py5.color(palette["B"]["r"], palette["B"]["g"], palette["B"]["b"]),
            "D": py5.color(palette["D"]["r"], palette["D"]["g"], palette["D"]["b"])
        }
        self.cubestep = self.colorconfig["cube-step-speed"]


configuration = configfile()

def getconfig():
    URL = str(Path(__file__).resolve().parent) + "/../config.json"
    try:
        with open(f'{URL}', 'r', encoding='utf-8') as file:
            configuration.colorconfig = json.load(file)
            print(configuration.colorconfig)
    except FileNotFoundError:
        print("no existe el archivo de configuracion, creando uno...") 
        URL = str(Path(__file__).resolve().parent) + "/config.json"
        with open(URL, "w", encoding="utf-8") as file:
            json.dump(CONFIG_DEFAULT, file, indent=4, ensure_ascii=False)
        print(f"Archivo de configuración creado en: {URL}")
    configuration.setcolors()
