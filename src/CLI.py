import json
import time
import threading
import queue
from representantes import get_reps1, get_reps2, get_reps3, get_reps4
from sympy.combinatorics import Permutation, PermutationGroup

debug = True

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
                #print("Resuelto")
                nuevocamino = nuevocamino[::-1]
                caminofinal = []
                for x in nuevocamino:
                    if "'" in x:
                        caminofinal.append(x.replace("'", ""))
                    elif "2" in x:
                        caminofinal.append(x)
                    else:
                        caminofinal.append(x + "'")
                print("solución: ")
                strsolve = ""
                for x in caminofinal:
                    strsolve += x + " "
                print(strsolve)
                #print("sol: ", caminofinal) #imprimimos la solución

                return caminofinal

class Rubik333:
    def __init__(self, v, w, rho, sigma):
        self.v = v[:]
        self.w = w[:]
        self.rho = rho[:]
        self.sigma = sigma[:]
    def __repr__(self):
        return f"v:{self.v}\nw:{self.w}\nrho:{self.rho}\nsigma:{self.sigma}"
    def __mul__(self, otro):
        rho_inv = [0]*8
        sigma_inv = [0]*12

        for i in range(8): rho_inv[otro.rho[i]] = i
        for i in range(12): sigma_inv[otro.sigma[i]] = i

        nuevo_v = [(otro.v[i] + self.v[rho_inv[i]]) % 3 for i in range(8)]
        nuevo_w = [(otro.w[i] + self.w[sigma_inv[i]]) % 2 for i in range(12)]

        nuevo_rho = [otro.rho[self.rho[i]] for i in range(8)]
        nuevo_sigma = [otro.sigma[self.sigma[i]] for i in range(12)]
        return Rubik333(nuevo_v, nuevo_w, nuevo_rho, nuevo_sigma)
    def inverso(self):
        inv_rho = [0] * 8
        for i in range(8): inv_rho[self.rho[i]] = i
        inv_sigma = [0] * 12
        for i in range(12): inv_sigma[self.sigma[i]] = i
        inv_v = [(-self.v[self.rho[i]]) % 3 for i in range(8)]
        inv_w = [(-self.w[self.sigma[i]]) % 2 for i in range(12)]
        return Rubik333(inv_v, inv_w, inv_rho, inv_sigma)
    def __eq__(self, otro):
        if not isinstance(otro, Rubik333):
            return False
        return self.v == otro.v and self.w == otro.w and self.rho == otro.rho and self.sigma == otro.sigma
ID_CUBO = Rubik333(
    [0]*8, [0]*12, 
    list(range(8)), list(range(12))
)
U = Rubik333(
    v=[0, 0, 0, 0, 0, 0, 0, 0],
    w=[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    rho=[1, 2, 3, 0, 4, 5, 6, 7],
    sigma=[1, 2, 3, 0, 4, 5, 6, 7, 8, 9, 10, 11] 
)
R = Rubik333(
    v=[0, 1, 2, 0, 0, 1, 2, 0],
    w=[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    rho=[0, 6, 1, 3, 4, 2, 5, 7], 
    sigma=[0, 7, 2, 3, 4, 5, 1, 9, 8, 6, 10, 11]
)
L = Rubik333(
    v=[2, 0, 0, 1, 2, 0, 0, 1],
    w=[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    rho=[3, 1, 2, 4, 7, 5, 6, 0],
    sigma=[0, 1, 2, 5, 3, 11, 6, 7, 8, 9, 10, 4]
)
D = Rubik333(
    v=[0, 0, 0, 0, 0, 0, 0, 0],
    w=[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    rho=[0, 1, 2, 3, 5, 6, 7, 4],
    sigma=[0, 1, 2, 3, 4, 5, 6, 7, 9, 10, 11, 8]
)
F = Rubik333(
    v=[0, 0, 1, 2, 1, 2, 0, 0],
    w=[0, 0, 1, 0, 0, 1, 1, 0, 1, 0, 0, 0],
    rho=[0, 1, 5, 2, 3, 4, 6, 7],
    sigma=[0, 1, 6, 3, 4, 2, 8, 7, 5, 9, 10, 11]
)
B = Rubik333(
    v=[1, 2, 0, 0, 0, 0, 1, 2],
    w=[1, 0, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0],
    rho=[7, 0, 2, 3, 4, 5, 1, 6],
    sigma=[4, 1, 2, 3, 10, 5, 6, 0, 8, 9, 7, 11]
)

u = U.inverso()
r = R.inverso()
l = L.inverso()
d = D.inverso()
f = F.inverso()
b = B.inverso()

U2 = U*U
R2 = R*R
L2 = L*L
D2 = D*D
F2 = F*F
B2 = B*B
def namegen(gen):
    if (gen == U):
        return "U"
    if (gen == R):
        return "R"
    if (gen == F):
        return "F"
    if (gen == D):
        return "D"
    if (gen == L):
        return "L"
    if (gen == B):
        return "B"
    if (gen == U2):
        return "U2"
    if (gen == R2):
        return "R2"
    if (gen == F2):
        return "F2"
    if (gen == D2):
        return "D2"
    if (gen == L2):
        return "L2"
    if (gen == B2):
        return "B2"

    if (gen == u):
        return "U'"
    if (gen == r):
        return "R'"
    if (gen == f):
        return "F'"
    if (gen == d):
        return "D'"
    if (gen == l):
        return "L'"
    if (gen == b):
        return "B'"

    return 0
def genname(name):
    if (name == "U"):
        return U
    if (name == "R"):
        return R
    if (name == "F"):
        return F
    if (name == "D"):
        return D
    if (name == "L"):
        return L
    if (name == "B"):
        return B
    if (name == "U2"):
        return U2
    if (name == "R2"):
        return R2
    if (name == "F2"):
        return F2
    if (name == "D2"):
        return D2
    if (name == "L2"):
        return L2
    if (name == "B2"):
        return B2
    if (name == "U'"):
        return u
    if (name == "R'"):
        return r
    if (name == "F'"):
        return f
    if (name == "D'"):
        return d
    if (name == "L'"):
        return l
    if (name == "B'"):
        return b
    return 0

def generar_H():
    gens = [tuple(g.rho) for g in (U2, D2, F2, B2, L2, R2)]
    H = {tuple(range(8))}
    frontera = [tuple(range(8))]
    while frontera:
        nueva = []
        for h in frontera:
            for g in gens:
                n = tuple(g[h[i]] for i in range(8))
                if n not in H:
                    H.add(n)
                    nueva.append(n)
        frontera = nueva
    return list(H)
H = generar_H()
if debug: print(f"Grupo H generado, orden: {len(H)}")
def obtener_firma_G0_G1(g):
    w_tupla = tuple(g.w)
    return w_tupla
def obtener_firma_G1_G2(g):
  v_tupla = tuple(g.v)
  e_slice_set = tuple(sorted(g.sigma[4:8]))
  return (v_tupla, e_slice_set)
def obtener_firma_G2_G3(estado):
    aristas = tuple(sorted(estado.sigma[i] for i in (0, 2, 8, 10)))
    rho = estado.rho
    esquinas = min(tuple(rho[h[i]] for i in range(8)) for h in H)
    return (aristas, esquinas)
def obtener_firma_G3_G4(g):
    v_tupla = tuple(g.v)
    w_tupla = tuple(g.w)
    rho = tuple(g.rho)
    sigma = tuple(g.sigma)
    return (v_tupla, w_tupla, rho, sigma)

archivoreps1 = False
archivoreps2 = False
archivoreps3 = False
archivoreps4 = False
def otrohilo(cola):
    print("Haciendo cosas")
    archivoreps1, archivoreps2, archivoreps3, archivoreps4 = (False, False, False, False)
    try:
        with open('src/representantes/G0-G1.json', 'r', encoding='utf-8') as file:
            repscamino1 = json.load(file)
        archivoreps1 = True
    except FileNotFoundError:
        pass
    try:
        with open('src/representantes/G1-G2.json', 'r', encoding='utf-8') as file:
            repscamino2 = json.load(file)
        archivoreps2 = True
    except FileNotFoundError:
        pass
    try:
        with open('src/representantes/G2-G3.json', 'r', encoding='utf-8') as file:
            repscamino3 = json.load(file)
        archivoreps3 = True
    except FileNotFoundError:
        pass
    try:
        with open('src/representantes/G3-G4.json', 'r', encoding='utf-8') as file:
            repscamino4 = json.load(file)
        archivoreps4 = True
    except FileNotFoundError:
        pass

    if not archivoreps1:
        get_reps1()
        with open('src/representantes/G0-G1.json', 'r', encoding='utf-8') as file:
            repscamino1 = json.load(file)
        archivoreps1 = True
    if not archivoreps2:
        get_reps2()
        with open('src/representantes/G1-G2.json', 'r', encoding='utf-8') as file:
            repscamino2 = json.load(file)
        archivoreps2 = True
    if not archivoreps3:
        get_reps3()
        with open('src/representantes/G2-G3.json', 'r', encoding='utf-8') as file:
            repscamino3 = json.load(file)
        archivoreps3 = True
    if not archivoreps4:
        get_reps4()
        with open('src/representantes/G3-G4.json', 'r', encoding='utf-8') as file:
            repscamino4 = json.load(file)
        archivoreps4 = True
    def construir_dict(caminos, obtener_firma):
        d = {}
        for camino in caminos:
            g = ID_CUBO
            for mov in camino:
                g = g * genname(mov)
            d[obtener_firma(g)] = camino
        return d
    inicioconfig = time.perf_counter()
    pasos = [
        (repscamino1, obtener_firma_G0_G1),
        (repscamino2, obtener_firma_G1_G2),
        (repscamino3, obtener_firma_G2_G3),
        (repscamino4, obtener_firma_G3_G4),
    ]

    dict_reps1, dict_reps2, dict_reps3, dict_reps4 = (construir_dict(caminos, firma) for caminos, firma in pasos)
    finalconfig = time.perf_counter()
    if debug: print(f"Tiempo configurando los representantes: {finalconfig - inicioconfig} segundos")
    cola.put((dict_reps1, dict_reps2, dict_reps3, dict_reps4))

cola = queue.Queue()
t2 = threading.Thread(target=otrohilo, args=(cola,))
t2.start()

def buscarsolvetw(scramble, dict_reps1, dict_reps2, dict_reps3, dict_reps4):
    print()
    print("Solución: ")
    if (scramble == ID_CUBO): 
        print("Cubo ya resuelto")
        return
    alg1 = dict_reps1[obtener_firma_G0_G1(scramble)]
    str = ""
    algo1 = []
    for i in alg1[::-1]:
        gen = namegen(genname(i).inverso())
        str += gen + " "
        algo1.append(gen)
    g1 = ID_CUBO
    for i in alg1:
        g1 = g1*genname(i)
    if (scramble*g1.inverso() == ID_CUBO):
        print(str, "Cubo resuelto!")
        return
    print(str, "Edges Orientated (EO)")
    alg2 = dict_reps2[obtener_firma_G1_G2(scramble*g1.inverso())]
    algo2 = []
    str = ""
    for i in alg2[::-1]:
        gen = namegen(genname(i).inverso())
        str += gen + " "
        algo2.append(gen)
    g2 = ID_CUBO
    for i in alg2:
        g2 = g2*genname(i)

    if (scramble*g1.inverso()*g2.inverso() == ID_CUBO):
        print(str, "Cubo resuelto!")
        return
    print(str, "Domino Reduction (DR)")
    alg3 = dict_reps3[obtener_firma_G2_G3(scramble*g1.inverso()*g2.inverso())]
    str = ""
    algo3 = []
    for i in alg3[::-1]:
        gen = namegen(genname(i).inverso())
        str += gen + " "
        algo3.append(gen)
    g3 = ID_CUBO
    for i in alg3:
        g3 = g3*genname(i)

    if (scramble*g1.inverso()*g2.inverso()*g3.inverso() == ID_CUBO):
        print(str, "Cubo esuelto!")
        return
    print(str, "Half Turn Reduction (HTR)")
    alg4 = dict_reps4[obtener_firma_G3_G4(scramble*g1.inverso()*g2.inverso()*g3.inverso())]
    str = ""
    algo4 = []
    for i in alg4[::-1]:
        gen = namegen(genname(i).inverso())
        str += gen + " "
        algo4.append(gen)
    print(str, "Cubo resuelto!")
    algfinal = algo1 + algo2 + algo3 + algo4
    return (algfinal)
hasget = False
print("Bienvenido al buscador de soluciones de cubo de Rubik 3x3x3")
run = True
# L B' L' B U' F' D L' U L U2 B D2 R D2 B2 F R2 D' L' D U B2 F D'
dict_reps1 = []
dict_reps2 = []
dict_reps3 = []
dict_reps4 = []


while run:
    print("Ingrese 1 para realizar una solve de 3x3, ingrese 2 para realizar una solve de 2x2, ingrese 3 para salir del programa")
    inp = input()
    if inp=="3": 
        run = False
        break
    if inp=="1":
        print("Ingrese una mezcla con cada movimiento separado por un espacio")
        mezclastr = input()
        partes = mezclastr.split(" ")
        mezclamoves = ID_CUBO
        if not mezclastr == "":
            for i in partes:
                mezclamoves = mezclamoves*genname(i)
        #print(mezclamoves)
        if not hasget: 
            t2.join()
            dict_reps1, dict_reps2, dict_reps3, dict_reps4 = cola.get()
            hasget = True
        buscarsolvetw(mezclamoves, dict_reps1, dict_reps2, dict_reps3, dict_reps4)
    if inp == "2": #solve de 2x2
        print("Ingrese una mezcla de R, U, F, con cada movimiento separo por un espacio")
        mezclastr = input()
        partes = mezclastr.split(" ")
        mezclamoves = Rubik222()
        if not mezclastr == "":
            for i in partes:
                mezclamoves = mezclamoves*nametogen222(i)
        buscarsol(Permutation(mezclamoves.state), generators1, generators2)

