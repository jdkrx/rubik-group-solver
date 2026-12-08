import py5
from py5ui import*
from pathlib import Path
from math import pi as PI

#imgenes globales
images = []
loadedimages = []
images_requested = False

fondos = []

posicion_fondo = 0


duracion_imagen = 12000
velocidad_imagen = -40

duracion_transicion = 1000


def loadImages():
    global images, loadedimages, fondo

    #cargar fondo
    carpeta = Path(__file__).resolve().parents[2] / "assets" / "creditos"

 # Cargar un único fondo estático
    ruta = carpeta / "fondo1.png"

    if ruta.exists():
        fondo = py5.load_image(str(ruta))
    else:
        print("ERROR: No se encontró el fondo")

    print("Ancho original:", fondo.width)
    print("Alto original:", fondo.height)
    print("Ancho ventana:", py5.width)
    print("Alto ventana:", py5.height)



    # Solicitar las imágenes principales
    for nombre in ["hacemuchotiempo1.png","cadenadesubgrupos2.png","image1.png","oscurasfronteras3.png","titulo4.png","image2.png","produccionacademica5.png", "image.png","elencoprincipal6.png","image14.png","consejodesabios7.png", "image3.png","departamentotecnico8.png", "image4.png","tecnologias9.png", "image5.png", "agradecimientosespeciales10.png", "image6.png", "ninguncuborubikfuedanado11.png", "image7.png"]:
        ruta = carpeta / nombre

        if ruta.exists():
            images.append(py5.request_image(str(ruta)))
            print("solicitud de carga realizada:", nombre)

        else:
            print("ERROR: No se encontró:", nombre)

    loadedimages = [None] * len(images)


def dibujarImagenes():

    tiempo = py5.millis()

    if len(images) == 0:
        return

    # Comprobar cuáles imágenes terminaron de cargar
    for i in range(len(images)):
        if loadedimages[i] is None and images[i].is_ready:
            loadedimages[i] = images[i].result
            print("Imagen cargada:", i)

    # Recorrer todas las imágenes
    for i in range(len(images)):

        # Momento en que comienza esta imagen
        inicio = i * duracion_imagen

        # Tiempo transcurrido desde su aparición
        tiempo_imagen = tiempo - inicio

        # Todavía no le corresponde aparecer
        if tiempo_imagen < 0:
            continue

        img = loadedimages[i]

        if img is None:
            continue

        # Calcular tamaño manteniendo proporciones
        escala = min(
            (py5.width * 0.7) / img.width,
            (py5.height * 0.5) / img.height
        )

        ancho = img.width * escala
        alto = img.height * escala

        # Centrar horizontalmente
        x = (py5.width - ancho) / 2

        # Posición vertical
        y = py5.height + velocidad_imagen * tiempo_imagen / 1000

        # Dibujar mientras la imagen no haya salido completamente
        if y + alto > 0:
            py5.image(img, x, y, ancho, alto)



def creditos():
    global images_requested

    py5.background(0)

    # Solicitar las imágenes una sola vez
    if not images_requested:
        images_requested = True
        loadImages()
    py5.translate(0, 0, -300)
    # Dibujar el fondo animado
    dibujarFondo()
    py5.rotate_x(PI/6)
    py5.translate(0,400,120)
    # Dibujar las imágenes centradas y en movimiento
    #
    dibujarImagenes()

def dibujarFondo():

    if fondo is None:
        return

    ancho = py5.width
    alto = py5.height

    # Mantener las proporciones y cubrir toda la ventana
    escala = max(
        ancho / fondo.width,
        alto / fondo.height
    )

    ancho_img = fondo.width * escala *2
    alto_img = fondo.height * escala *2

    # Centrar el fondo
    x = (ancho - ancho_img) / 2
    y = (alto - alto_img) / 2

    py5.image_mode(py5.CORNER)
    py5.image(fondo, x, y, ancho_img, alto_img)
