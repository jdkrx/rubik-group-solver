import py5
from py5ui import *
from pathlib import Path
from math import pi as PI

# --- Estado global ---
images = []
loadedimages = []
images_requested = False
fondo = None
fondos = []
posicion_fondo = 0

# --- Referencia de diseño (1080p) ---
ANCHO_REF = 1920
ALTO_REF  = 1080
VEL_REF  = -40
GAP_REF  = 86.4

# --- Tamaños por índice ---
ANCHO_IMG_FACTOR     = 0.3             # factor normal: 80% del ancho de ventana
ANCHO_IMG_FACTOR_PEQ = 0.2             # factor chicas: 55% del ancho de ventana
INDICES_PEQUENAS     = {2, 5, 7, 9, 11, 13, 15, 17, 19}       # ← índices base 0 de las imágenes chicas

duracion_transicion = 1000

# --- Estado de la animación ---
tiempo_inicio       = None
start_times         = None
start_times_key     = None
secuencia_terminada = False


# ------------------------------------------------------------------
# Hooks
# ------------------------------------------------------------------
def on_creditos_fin():
    pass


def reset_creditos():
    global tiempo_inicio, start_times, start_times_key, secuencia_terminada
    tiempo_inicio       = None
    start_times         = None
    start_times_key     = None
    secuencia_terminada = False


# ------------------------------------------------------------------
# Escala: depende del índice (grande o chica)
# ------------------------------------------------------------------
def escala_img(img, index):
    factor = ANCHO_IMG_FACTOR_PEQ if index in INDICES_PEQUENAS else ANCHO_IMG_FACTOR
    return (py5.width * factor) / img.width


def compute_start_times():
    k   = py5.height / ALTO_REF
    v   = abs(VEL_REF) * k
    gap = GAP_REF * k

    times = [0.0]
    for i in range(1, len(images)):
        prev = loadedimages[i - 1]
        if prev is None:
            alto = py5.height * 0.4
        else:
            alto = prev.height * escala_img(prev, i - 1)   # ← índice previo
        times.append(times[-1] + (alto + gap) / v * 1000.0)
    return times


# ------------------------------------------------------------------
# Carga
# ------------------------------------------------------------------
def loadImages():
    global images, loadedimages, fondo
    carpeta = Path(__file__).resolve().parents[2] / "assets" / "creditos"

    ruta = carpeta / "fondo1.png"
    if ruta.exists():
        fondo = py5.load_image(str(ruta))
    else:
        print("ERROR: no se encontró el fondo")

    for nombre in [
        "hacemuchotiempo1.png", "cadenadesubgrupos2.png", "image1.png",
        "oscurasfronteras3.png", "titulo4.png", "image2.png",
        "produccionacademica5.png", "image.png",
        "elencoprincipal6.png", "image14.png",
        "consejodesabios7.png", "image3.png",
        "departamentotecnico8.png", "image4.png",
        "tecnologias9.png", "image5.png",
        "agradecimientosespeciales10.png", "image6.png",
        "ninguncuborubikfuedanado11.png", "image7.png",
    ]:
        ruta = carpeta / nombre
        if ruta.exists():
            images.append(py5.request_image(str(ruta)))
        else:
            print("ERROR: no se encontró:", nombre)

    loadedimages = [None] * len(images)


# ------------------------------------------------------------------
# Dibujo
# ------------------------------------------------------------------
def dibujarImagenes():
    global start_times, start_times_key, tiempo_inicio, secuencia_terminada

    if secuencia_terminada:
        return
    if len(images) == 0:
        return

    for i in range(len(images)):
        if loadedimages[i] is None and images[i].is_ready:
            loadedimages[i] = images[i].result

    if any(img is None for img in loadedimages):
        return

    if tiempo_inicio is None:
        tiempo_inicio = py5.millis()

    key = (py5.width, py5.height)
    if start_times_key != key:
        start_times = compute_start_times()
        start_times_key = key

    tiempo = py5.millis() - tiempo_inicio
    k      = py5.height / ALTO_REF
    vel    = VEL_REF * k

    ultima_fuera = False

    for i in range(len(images)):
        if start_times[i] > tiempo:
            continue

        t_img = tiempo - start_times[i]
        img = loadedimages[i]

        escala = escala_img(img, i)               # ← ahora recibe el índice
        ancho  = img.width  * escala
        alto   = img.height * escala

        x = (py5.width - ancho) / 2
        y = py5.height + vel * t_img / 1000.0

        py5.image(img, x, y, ancho, alto)

        if i == len(images) - 1 and (y + alto) < 0:
            ultima_fuera = True

    if ultima_fuera:
        secuencia_terminada = True
        on_creditos_fin()


# ------------------------------------------------------------------
# Créditos
# ------------------------------------------------------------------
def creditos():
    global images_requested

    py5.background(0)
    if not images_requested:
        images_requested = True
        loadImages()

    k = py5.height / ALTO_REF
    py5.translate(0, 0, -300 * k)
    dibujarFondo()
    py5.rotate_x(6*PI / 24)
    py5.translate(0, 400 * k, 120 * k)
    dibujarImagenes()


# ------------------------------------------------------------------
# Fondo
# ------------------------------------------------------------------
def dibujarFondo():
    if fondo is None:
        return
    ancho = py5.width
    alto  = py5.height
    escala = max(ancho / fondo.width, alto / fondo.height)
    ancho_img = fondo.width  * escala * 2
    alto_img  = fondo.height * escala * 2
    x = (ancho - ancho_img) / 2
    y = (alto  - alto_img ) / 2
    py5.image_mode(py5.CORNER)
    py5.image(fondo, x, y, ancho_img, alto_img)
