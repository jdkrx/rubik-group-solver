import py5
from py5ui import*
from pathlib import Path


#imgenes globales
images = []
loadedimages = []
images_requested = False

fondos = []

posicion_fondo = 0


duracion_imagen = 10000
velocidad_imagen = 30

duracion_transicion = 2000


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
    for nombre in ["image.png", "image2.png", "image3.png","image4.png","image5.png","image6.png","image8.png","image9.png"]:
        ruta = carpeta / nombre

        if ruta.exists():
            images.append(py5.request_image(str(ruta)))
            print("solicitud de carga realizada:", nombre)

        else:
            print("ERROR: No se encontró:", nombre)

    loadedimages = [None] * len(images)



def dibujarImagenes():

    tiempo = py5.millis()

    # Comprobar que existan imágenes
    if len(images) == 0:
        return

    # Comprobar cuáles imágenes terminaron de cargar
    for i in range(len(images)):
        if loadedimages[i] is None and images[i].is_ready:
            loadedimages[i] = images[i].result
            print("Imagen cargada:", i)

    # Elegir qué imagen mostrar
    indice = (tiempo // duracion_imagen) % len(images)
    img = loadedimages[indice]

    # Si todavía no terminó de cargar, no dibujarla
    if img is None:
        return

    # Tiempo transcurrido mostrando esta imagen
    tiempo_imagen = tiempo % duracion_imagen

    # Calcular tamaño manteniendo las proporciones
    escala = min(
        (py5.width * 0.7) / img.width,
        (py5.height * 0.5) / img.height
    )

    ancho = img.width * escala
    alto = img.height * escala

    # Centrar horizontalmente
    x = (py5.width - ancho)/2

    # Desplazar la imagen hacia abajo
    y = (py5.height - alto) / 2 + velocidad_imagen * tiempo_imagen / 1000

    py5.image(img, x, y, ancho, alto)





def creditos():
    global images_requested

    py5.background(0)

    # Solicitar las imágenes una sola vez
    if not images_requested:
        images_requested = True
        loadImages()

    # Dibujar el fondo animado
    dibujarFondo()

    # Dibujar las imágenes centradas y en movimiento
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

    ancho_img = fondo.width * escala
    alto_img = fondo.height * escala

    # Centrar el fondo
    x = (ancho - ancho_img) / 2
    y = (alto - alto_img) / 2

    py5.image_mode(py5.CORNER)
    py5.image(fondo, x, y, ancho_img, alto_img)
