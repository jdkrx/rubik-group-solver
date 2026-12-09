import py5
from py5ui import *
from pathlib import Path
from math import pi as PI
import math

# --- Estado global ---
images = []
loadedimages = []
images_requested = False
fondo = None
fondos = []
posicion_fondo = 0

#objetos flotantes
objetos_flotantes = []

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
    global images, loadedimages, fondo, r2d2
    carpeta = Path(__file__).resolve().parents[2] / "assets" / "creditos"


    global objetos_flotantes

    datos_objetos = [
        ("r2d2.png", 2000, 10000),
        ("amongus.png", 20000, 30000),
        ("bb-8.png", 40000, 50000),
        ("icon.png", 60000, 70000),
        ("santiMiranda.png", 80000, 90000),

        ("r2d2.png", 100000, 110000),
        ("amongus.png", 120000, 130000),
        ("bb-8.png", 140000, 150000),
        ("icon.png", 160000, 170000),
        ("santiMiranda.png", 180000, 190000),

        ("r2d2.png", 200000, 210000),
        ("amongus.png", 220000, 230000),
        ("bb-8.png", 240000, 250000),
        ("icon.png", 260000, 270000),
        ("santiMiranda.png", 280000, 290000),

        ("r2d2.png", 300000, 310000),
        ("amongus.png", 320000, 330000),
        ("bb-8.png", 340000, 350000),
        ("icon.png", 360000, 370000),
        ("santiMiranda.png", 380000, 390000)



    ]




    for nombre, inicio, fin in datos_objetos:
        ruta = carpeta / nombre

        if ruta.exists():
            img = py5.load_image(str(ruta))

            # Configurar movimiento de cada objeto
            if nombre == "r2d2.png":
                velocidad_x = 1
                velocidad_rotacion = 0.002
                tamano = 90

            elif nombre == "amongus.png":
                velocidad_x = -2
                velocidad_rotacion = -0.005
                tamano = 90

            elif nombre == "bb-8.png":
                velocidad_x = 0.5
                velocidad_rotacion = 0.001
                tamano = 120

            elif nombre == "icon.png":
                velocidad_x = 0.6
                velocidad_rotacion = 0.002
                tamano = 80

            elif nombre == "santiMiranda.png":
                velocidad_x = 0.8
                velocidad_rotacion = 0.001
                tamano = 80

            # Guardar objeto y sus propiedades
            objetos_flotantes.append({
                "imagen": img,
                "inicio": inicio,
                "fin": fin,
                "lado": "izquierda" if py5.random(1) < 0.5 else "derecha",
                "x": py5.random(40, 180) if py5.random(1) < 0.5 else py5.random(py5.width - 180, py5.width - 40),
                "y": py5.random(0, py5.height),
                "velocidad_y": py5.random(0.5, 2),
                "angulo": 0,
                "velocidad_rotacion": velocidad_rotacion,
                "tamano": tamano
            })

        else:
            print("ERROR: No se encontró:", nombre)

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
        "ninguncuborubikfuedanado11.png", "image7.png", "image8.png"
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


def dibujarObjetosFlotantes():

    if tiempo_inicio is None:
        return

    # Cargar las imágenes principales cuando estén listas
    for i in range(len(images)):
        if loadedimages[i] is None and images[i].is_ready:
            loadedimages[i] = images[i].result

    # Esperar a que estén cargadas todas las imágenes principales
    if any(img is None for img in loadedimages):
        return

    tiempo = py5.millis() - tiempo_inicio

    # --------------------------------------------------
    # Calcular el espacio ocupado por las imágenes centrales
    # --------------------------------------------------

    mitad_central = 0

    for i, img in enumerate(loadedimages):
        escala = escala_img(img, i)
        ancho = img.width * escala

        mitad_central = max(mitad_central, ancho / 2)

    margen = 25
    limite_central = mitad_central + margen

    centro = py5.width / 2

    # --------------------------------------------------
    # Dibujar objetos flotantes
    # --------------------------------------------------

    for objeto in objetos_flotantes:

        if not (objeto["inicio"] <= tiempo <= objeto["fin"]):
            continue

        tamano = objeto["tamano"]
        radio = tamano / 2

        # Determinar el espacio disponible según su lado
        if objeto["lado"] == "izquierda":

            x_min = radio + 10
            x_max = centro - limite_central - radio

        else:

            x_min = centro + limite_central + radio
            x_max = py5.width - radio - 10

        # Si no hay espacio suficiente, no dibujar
        if x_max <= x_min:
            continue

        # Asignar una posición horizontal estable
        if "x_lateral" not in objeto:
            objeto["x_lateral"] = py5.random(x_min, x_max)

        # Mantener la imagen dentro de su zona
        objeto["x_lateral"] = max(
            x_min,
            min(objeto["x_lateral"], x_max)
        )

        # Movimiento exclusivamente vertical
        objeto["y"] += objeto["velocidad_y"]

        # Volver a aparecer arriba al salir por abajo
        if objeto["y"] > py5.height + tamano:
            objeto["y"] = -tamano

        # Rotación independiente
        objeto["angulo"] += objeto["velocidad_rotacion"]

        py5.push_matrix()

        py5.translate(objeto["x_lateral"], objeto["y"])
        py5.rotate(objeto["angulo"])

        py5.image_mode(py5.CENTER)

        py5.image(
            objeto["imagen"],
            0, 0,
            tamano, tamano
        )

        py5.pop_matrix()

    py5.image_mode(py5.CORNER)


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
    dibujarObjetosFlotantes()
    py5.rotate_x(6*PI / 24)
    py5.translate(0, 400 * k, 120 * k)
    # Objetos flotantes detrás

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
