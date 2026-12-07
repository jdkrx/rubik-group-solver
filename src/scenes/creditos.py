import py5
from py5ui import*
from pathlib import Path


images = []
loadedimages = []
hasloaded = False

def loadImages():
    global images
    images.append(py5.request_image(f"{Path(__file__).resolve().parent}/../../assets/creditos/image.png"))


def creditos():
    py5.background(255)
    global hasloaded, images, loadedimages

    if len(images) == 0:
        loadImages()

    if not hasloaded:
      isReady =True

      for x in images:
        if not x.is_ready or len(images) < 1:
            isReady = False

      if isReady and len(images) == 1:
          hasloaded = True

          for x in images:
            loadedimages.append(x.result)
    if hasloaded:py5.image(loadedimages[0],300,3S00)
