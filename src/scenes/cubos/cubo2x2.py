import py5
import json
from sympy.combinatorics import Permutation, PermutationGroup
from pathlib import Path
from time import perf_counter as getTime 
from math import pi as PI

U_sympy = Permutation(20)(0, 1, 2, 3)(4, 15, 11, 7)(5, 16, 12, 8)
R_sympy = Permutation(11, 12, 13, 14)(2, 15, 20, 9)(1, 17, 19, 8)
F_sympy = Permutation(20)(7, 8, 9, 10)(2, 14, 18, 5)(3, 11, 19, 6)
G0 = PermutationGroup(R_sympy, U_sympy, F_sympy)
G1 = PermutationGroup(R_sympy, U_sympy)

# giros dobles e inversos
U2_sympy = U_sympy**2
F2_sympy = F_sympy**2
R2_sympy = R_sympy**2
u_sympy  = U_sympy**-1
f_sympy  = F_sympy**-1
r_sympy  = R_sympy**-1

generators1 = [U2_sympy, R2_sympy, F2_sympy, U_sympy, R_sympy, F_sympy, u_sympy, r_sympy, f_sympy]
generators2 = [U2_sympy, R2_sympy, U_sympy, R_sympy, u_sympy, r_sympy]

def namegen_sympy(gen):
    if (gen==U_sympy):
        return "U"
    if (gen == R_sympy):
        return "R"
    if (gen == F_sympy):
        return "F"
    if (gen == U_sympy**2):
        return "U2"
    if (gen == R_sympy**2):
        return "R2"
    if (gen == F_sympy**2):
        return "F2"
    if (gen == U_sympy**3):
        return "U'"
    if (gen == R_sympy**3):
        return "R'"
    if (gen == F_sympy**3):
        return "F'"
    return 0

def buscarsol(g0, gens0, gens1):
    vertices = set() # inicializamos el conjunto de vertices
    aristas = [] # y también el de aristas
    vertices.add(g0) # añadimos nuestro elemento inicial
    tovisit = [(g0, [])]
    # tovisit es la lista de vértices que debemos visitar
    # para expandir el ``árbol'' 
    nodosg1 = 0 # un contador de nodos que llevamos en G1
    hasenterG1 = False # Guardamos si ya entramos a G1
    while tovisit: # mientras aun queden elementos por visitar
        # eliminamos el primer elemento de la lista y guardamos su valor
        actual, caminoactual = tovisit.pop(0) # (estado, giros hasta el estado)

        if G1.contains(actual): # si nuestro estado está en G1
            generatorstouse = gens1 # usaremos los generadores de G1
            nodosg1+= 1 # y aumentamos el contador
            if (nodosg1 %1000 == 0): 
                # pequeña alerta para llevar la cuenta de nodos
                print(nodosg1, " en G1")
            if not hasenterG1: # si es la primera vez que entramos
                hasenterG1 = True
                print("entrando en G1") # avisamos que ya entramos a G1
                tovisit = [(actual, caminoactual)] # ``podamos'' las ramas por 
                # visitar pues  solo nos interesa continuar la que ya entró a G1

                vertices = set() # reiniciamos el conjunto de vértices
                vertices.add(actual) # con el vértice que si llegó a G1
        else: # Si no estamos en G1
            generatorstouse = gens0 # usamos los generadores de G0
        
        # Para cada vértice que no hemos visitado
        for gen in generatorstouse: # iteramos por cada generador
            vecino = actual*gen # generamos vecinos
            nombregiro = namegen_sympy(gen) # Guardamos el nombre del giro que
            # identifica a este vecino

            # esta es la lista de movimientos que llevamos hasta este vecino
            nuevocamino = caminoactual + [nombregiro] 
            # Añadimos la nueva arista al conjunto
            aristas.append((actual, vecino, namegen_sympy(gen)))
            if vecino not in vertices: #si el vecino es nuevo
                vertices.add(vecino) # añadimos el vecino
                # y también en la lista de vecinos por visitar
                tovisit.append((vecino, nuevocamino)) 
            # si el vecino es la identidad
            if vecino.is_identity: # significa que el cubo está resuelto
                print("Resuelto")
                nuevocamino = nuevocamino[::-1]
                caminofinal = []
                for x in nuevocamino:
                    if "'" in x:
                        caminofinal.append(x.replace("'", ""))
                    elif "2" in x:
                        caminofinal.append(x)
                    else:
                        caminofinal.append(x + "'")
                print("sol: ", caminofinal) #imprimimos la solución

                return caminofinal
palette = {
    "U": py5.color(255, 255, 255),
    "L": py5.color(255, 128, 0),
    "F": py5.color(0,255,0),
    "R": py5.color(255, 0, 0),
    "B": py5.color(0, 0, 255),
    "D": py5.color(255, 255, 0)
}
def getcolor(x, palette): # en el array de estado guardamos el color con un numero, esta funcion traduce los numeros a colores
    if x==0:
        return palette["U"]
    if x==1:
        return palette["L"]
    if x==2:
        return palette["F"]
    if x==3:
        return palette["R"]
    if x==4:
        return palette["B"]
    if x==5:
        return palette["D"]
    return False
#vale
sizetile = 100
setcoord = [# un array con las instrucciones para llegar a cada pegatina del cubo
            # [ (rotacionx, rotaciony), translate(x, y, z) ] -> id de pieza en el espacio de piezas
            [(PI/2, 0), (-0.5*sizetile, -sizetile, -0.5*sizetile)],                  #0
            [(PI/2, 0), (0.5*sizetile, -sizetile, -0.5*sizetile)],                   #1
            [(PI/2, 0), (0.5*sizetile, -sizetile, 0.5*sizetile)],                    #2
            [(PI/2, 0), (-0.5*sizetile, -sizetile, 0.5*sizetile)],                   #3     U
            [(0, PI/2), (-sizetile, -0.5*sizetile, -0.5*sizetile)],                  #4
            [(0, PI/2), (-sizetile, -0.5*sizetile, 0.5*sizetile)],                   #5
            [(0, PI/2), (-sizetile, 0.5*sizetile, 0.5*sizetile)],                    #6     L
            [(0, 0), (-0.5*sizetile, -0.5*sizetile, sizetile)],                      #7
            [(0, 0), (0.5*sizetile, -0.5*sizetile, sizetile)],                       #8
            [(0, 0), (0.5*sizetile, 0.5*sizetile, sizetile)],                        #9
            [(0, 0), (-0.5*sizetile, 0.5*sizetile, sizetile)],                       #10    F
            [(0, PI/2), (sizetile, -0.5*sizetile, 0.5*sizetile)],                    #11
            [(0, PI/2), (sizetile, -0.5*sizetile, -0.5*sizetile)],                   #12
            [(0, PI/2), (sizetile, 0.5*sizetile, -0.5*sizetile)],                    #13
            [(0, PI/2), (sizetile,0.5*sizetile, 0.5*sizetile)],                      #14    R
            [(0, 0), (0.5*sizetile, -0.5*sizetile, -sizetile)],                      #15
            [(0, 0), (-0.5*sizetile, -0.5*sizetile, -sizetile)],                     #16
            [(0, 0), (0.5*sizetile, 0.5*sizetile, -sizetile)],                       #17    B
            [(PI/2, 0), (-0.5*sizetile, sizetile, 0.5*sizetile)],                    #18
            [(PI/2, 0), (0.5*sizetile, sizetile, 0.5*sizetile)],                     #19
            [(PI/2, 0), (0.5*sizetile, sizetile, -0.5*sizetile)]                     #20    D
]
setcoordfixedpiece = [
                    [(0, PI/2), (-sizetile, 0.5*sizetile, -0.5*sizetile)],                  #L
                    [(0, 0), (-0.5*sizetile, 0.5*sizetile, -sizetile)],                      #B
                    [(PI/2, 0), (-0.5*sizetile, sizetile, -0.5*sizetile)],                   #D
]
#fin
R_layer = {11, 12, 13, 14, 1, 2, 15, 17, 8, 9, 19, 20}
U_layer = {0, 1, 2, 3, 4, 5, 7, 8, 11, 12, 15, 16}
F_layer = {7, 8, 9, 10, 5, 6, 3, 2, 11, 14, 18, 19}

layers = {"R": R_layer, "U": U_layer, "F": F_layer, "": set()}



def from0_20tocolor(x, palette):
    if (0  <= x <= 3):  return getcolor(0, palette)
    if (4  <= x <= 6):  return getcolor(1, palette)
    if (7  <= x <= 10): return getcolor(2, palette)
    if (11 <= x <= 14): return getcolor(3, palette)
    if (15 <= x <= 17): return getcolor(4, palette)
    if (12 <= x <= 20): return getcolor(5, palette)
    return False
def from0_2tocolor(x, palette):
    if (x == 0):  return getcolor(1, palette)
    if (x == 1):  return getcolor(4, palette)
    if (x == 2): return getcolor(5, palette)
    return False
def nametogen222(name):
    if name == "R":  return R_222
    if name == "R'": return r_222
    if name == "F":  return F_222
    if name == "F'": return f_222
    if name == "U":  return U_222
    if name == "U'": return u_222
    if name == "F2": return F2_222
    if name == "R2":  return R2_222
    if name == "U2": return U2_222

    return Rubik222()


class Rubik222:
    def __init__(self, state=list(range(21))):
        self.state = state
        self.inicio = 0 # una variable que nos guarda la marca temporal de cuando se inicia la animacion de girar una cara
        self.startTurningtrigger = False # par de variables que indican cuando se inicia/termina la animacion de giro
        self.stopTurningtrigger = False
        self.faceToTurn = "" # un indicador de que cara se esta girando
        self.direction = 1 # nos dice si el giro es horario (1) o antihorario (-1)
        self.palette = palette

        self.toSolve = [] # Aqui guardamos la solucion que debe auto ejecutar el cubo en modo autosolve
        self.turning = False # nos dice si el cubo esta en medio un giro en una solucion automatica 
        self.iniciosolve = 0 # marca de tiempo cuando empieza a resolverse
        self.index = 0 # en que paso va de la solucion
        self.step = 0.3
    def display(self, t):
        if self.index != len(self.toSolve) and not self.turning:
            move = self.toSolve[self.index]
            self.turn(move.replace("2", ""))
            self.turning = True
        if (self.index < len(self.toSolve) and getTime() - self.inicio > self.step):
            self.iniciosolve = getTime()
            self.turning = False
            if not ("2" in self.toSolve[self.index]):
                self.index += 1
            else:
                self.toSolve[self.index] = self.toSolve[self.index].replace("2", "")
        if(self.state == list(range(21))):
            self.toSolve = []
            self.turning = False
            self.iniciosolve = 0
            self.index = 0
        axes = {
            "R": (1, 0, 0),
            "L": (-1, 0, 0),
            "U": (0, -1, 0),
            "D": (0, 1, 0),
            "F": (0, 0, 1),
            "B": (0, 0, -1)
        }
        for i in range(len(setcoord)):
            x = setcoord[i][1][0] # grabamos las coords xyz que teniamos guardadas para cada pieza
            y = setcoord[i][1][1]
            z = setcoord[i][1][2]
            
            with py5.push_matrix():
                if self.faceToTurn != "" and self.startTurningtrigger:
                    if (i in layers[self.faceToTurn]):
                        if (getTime() - self.inicio >= 0.2):
                            self.stopTurningtrigger = True
                        if self.faceToTurn in axes: 
                            angle = self.direction*(getTime() - self.inicio)*PI/(2*0.2)
                            py5.rotate(angle, *axes[self.faceToTurn])


                py5.translate(x*t, y*t, z*t)
                py5.rotate_x(setcoord[i][0][0])
                py5.rotate_y(setcoord[i][0][1])
                py5.fill(from0_20tocolor(self.state[i], self.palette)) # seleccionamos el color de cada pegatina
                py5.rect_mode(py5.CENTER)
                py5.rect(0, 0, sizetile, sizetile) # dibujamos un cuadro de ese color
                py5.rect_mode(py5.CORNER)

        for i in range(3):
            x = setcoordfixedpiece[i][1][0]
            y = setcoordfixedpiece[i][1][1]
            z = setcoordfixedpiece[i][1][2]
            with py5.push_matrix():
                py5.translate(x*t, y*t, z*t)
                py5.rotate_x(setcoordfixedpiece[i][0][0])
                py5.rotate_y(setcoordfixedpiece[i][0][1])
                py5.fill(from0_2tocolor(i, self.palette)) # seleccionamos el color de cada pegatina
                py5.rect_mode(py5.CENTER)
                py5.rect(0, 0, sizetile, sizetile) # dibujamos un cuadro de ese color
                py5.rect_mode(py5.CORNER)
        if self.stopTurningtrigger:
            move = self.faceToTurn
            if self.direction == -1: move += "'"
            if self.direction ==  2: move += "2"
            self.mul(move)
            self.stopTurningtrigger = False
            self.startTurningtrigger = False
            self.faceToTurn = ""
    def invertir(self):
        inv = [0]*21
        for i in range(21): inv[self.state[i]] = i
        return Rubik222(inv)
    def __mul__(self, other):
        comp = [self.state[other.state[i]] for i in range(21)]
        return Rubik222(comp)
    def mul(self, move):
        comp = [self.state[nametogen222(move).state[i]] for i in range(21)]
        self.state = comp
    def turn(self, giro): # funcion para animar un giro
        if (self.startTurningtrigger): # si estaba girando de antes adelantamos el giro
            self.startTurningtrigger = False
            move = self.faceToTurn
            if self.direction == -1: move += "'"
            if self.direction ==  2: move += "2"
            self.mul(move) # añadimos el giro al estado del cubo, pues esto se hace al final de la animacion
            # al cancelar la animacion no se actualiza el estado interno del cubo asi que lo hacemos manualmente
        self.inicio = getTime() # marcamos en que tiempo empezo el giro
        self.startTurningtrigger = True # volvemos a triggerear el incio de giro
        self.stopTurningtrigger = False # desactivamos el trigger de dejar de girar
        dir = 1
        if "'" in giro:
            giro = giro.replace("'", "") # quitamos la inversion de giro para guardar solo la cara
            dir *= -1 #invertimos la direccion
        self.faceToTurn = giro
        self.direction = dir
    def solve(self): # le pasamos los diccionarios a usar y resolvemos con el metodo de thistlethwaite
        self.toSolve = self.getsolve()
        self.iniciosolve = getTime()
        self.index = 0
    def getsolve(self):
        return buscarsol(Permutation(self.state), generators1, generators2)

ID_222 = Rubik222()
r_222 = Rubik222([0, 17, 15, 3, 4, 5, 6, 7, 1, 2, 10, 12, 13, 14, 11, 20, 16, 19, 18, 8, 9])
u_222 = Rubik222([1, 2, 3, 0, 15, 16, 6, 4, 5, 9, 10, 7, 8, 13, 14, 11, 12, 17, 18, 19, 20])
f_222 = Rubik222([0, 1, 14, 11, 4, 2, 3, 8, 9, 10, 7, 19, 12, 13, 18, 15, 16, 17, 5, 6, 20])
R_222 = r_222.invertir()
U_222 = u_222.invertir()
F_222 = f_222.invertir()
R2_222 = R_222*R_222
U2_222 = U_222*U_222
F2_222 = F_222*F_222
