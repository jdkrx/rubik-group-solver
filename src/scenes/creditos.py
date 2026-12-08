import py5
from py5ui import*
from pathlib import Path


#imgenes globales
images = []
loadedimages = []
images_requested = False

fondos = []

posicion_fondo = 0
velocidad_fondo = 1

duracion_imagen = 10000
velocidad_imagen = 30

duracion_transicion = 2000


def loadImages():
    global images, loadedimages, fondo

    #cargar fondo
    carpeta = Path(__file__).resolve().parents[2] / "assets" / "creditos"

# Cargar los fondos
    for nombre in ["fondo.png", "fondo2.png", "fondo3.png"]:
        ruta = carpeta / nombre

        if ruta.exists():
            fondos.append(py5.load_image(str(ruta)))

    if fondos:
        fondo = fondos[0]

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
    x = py5.width/2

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
    global posicion_fondo

    if len(fondos) == 0:
       return

    tiempo = py5.millis()

    # Duración del ciclo según la cantidad real de imágenes
    duracion_ciclo = duracion_imagen * max(len(images), 1)

    if duracion_ciclo == 0:
        return

    ciclo = tiempo % duracion_ciclo



    indice = (tiempo // duracion_ciclo) % len(fondos)
    siguiente = (indice + 1) % len(fondos)

    # Transición gradual
    inicio_transicion = duracion_ciclo - duracion_transicion

    if ciclo >= inicio_transicion:
        alpha = int(
            255 * (ciclo - inicio_transicion) / duracion_transicion
        )
    else:
        alpha = 0

    ancho = py5.width
    alto = py5.height

    # Dibujar fondo actual
    dibujarFondoDesplazado(fondos[indice], ancho, alto, 255)

    # Dibujar siguiente fondo gradualmente
    if alpha > 0:
        dibujarFondoDesplazado(fondos[siguiente], ancho, alto, alpha)

    posicion_fondo += velocidad_fondo




def dibujarFondoDesplazado(img, ancho, alto, alpha):
    # Escalar para cubrir toda la pantalla sin deformar
    escala = max(
        ancho / img.width,
        alto / img.height
    )

    ancho_img = img.width * escala
    alto_img = img.height * escala

    # Centrar horizontal y verticalmente
    x = py5.width / 2
    desplazamiento = posicion_fondo % alto_img
    y = (alto - alto_img) / 2 + desplazamiento

    py5.tint(255, alpha)
    # Dos copias para conseguir movimiento continuo
    py5.image(img, x, y, ancho_img, alto_img)
    py5.image(img, x, y - alto_img, ancho_img, alto_img)

    py5.no_tint()
