import json
import time
import threading
import queue
from representantes import get_reps1, get_reps2, get_reps3, get_reps4
from sympy.combinatorics import Permutation, PermutationGroup
from pathlib import Path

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

R_pyra  = Permutation(35)(7, 29, 21)(3, 28, 20)(6, 30, 25)(8, 22, 27)
L_pyra  = Permutation(35)(1, 20, 12)(5, 19, 11)(6, 23, 10)(4, 18, 9)
U_pyra  = Permutation(1, 15, 30)(2, 14, 34)(3, 10, 33)(0, 13, 35)
B_pyra  = Permutation(35)(23, 28, 15)(24, 32, 16)(25, 33, 12)(26, 31, 17)
r_pyra = Permutation(35)(8, 22, 27)
l_pyra = Permutation(35)(4, 18, 9)
u_pyra = Permutation(0, 13, 35)
b_pyra = Permutation(35)(26, 31, 17)

G0_pyra = PermutationGroup(R_pyra, L_pyra, U_pyra, B_pyra, r_pyra, l_pyra, u_pyra, b_pyra)
G1_pyra = PermutationGroup(R_pyra, L_pyra, U_pyra, B_pyra)
G2_pyra = PermutationGroup(R_pyra, U_pyra)

R2_pyra = R_pyra**2
L2_pyra = L_pyra**2
U2_pyra = U_pyra**2
B2_pyra = B_pyra**2
r2_pyra = r_pyra**2
l2_pyra = l_pyra**2
u2_pyra = u_pyra**2
b2_pyra = b_pyra**2


generators0_pyra = [r_pyra, l_pyra, u_pyra, b_pyra, r2_pyra, l2_pyra, u2_pyra, b2_pyra]
generators1_pyra = [R_pyra, L_pyra, U_pyra, B_pyra, R2_pyra, L2_pyra, U2_pyra, B2_pyra]
generators2_pyra = [R_pyra, U_pyra, R2_pyra, U2_pyra]

def namegen_pyra(gen):
    if (gen == U_pyra):
        return "U"
    if (gen == R_pyra):
        return "R"
    if (gen == L_pyra):
        return "L"
    if (gen == B_pyra):
        return "B"
    if (gen == r_pyra):
        return "r"
    if (gen == l_pyra):
        return "l"
    if (gen == u_pyra):
        return "u"
    if (gen == b_pyra):
        return "b"

    if (gen == U2_pyra):
        return "U'"
    if (gen == R2_pyra):
        return "R'"
    if (gen == L2_pyra):
        return "L'"
    if (gen == B2_pyra):
        return "B'"
    if (gen == r2_pyra):
        return "r'"
    if (gen == l2_pyra):
        return "l'"
    if (gen == u2_pyra):
        return "u'"
    if (gen == b2_pyra):
        return "b'"


    return 0
def genname_pyra(gen):
    if (gen == "U"): return U_pyra
    if (gen == "R"): return R_pyra
    if (gen == "L"): return L_pyra
    if (gen == "B"): return B_pyra
    if (gen == "r"): return r_pyra
    if (gen == "l"): return l_pyra
    if (gen == "u"): return u_pyra
    if (gen == "b"): return b_pyra

    if (gen == "U'"): return U2_pyra
    if (gen == "R'"): return R2_pyra
    if (gen == "L'"): return L2_pyra
    if (gen == "B'"): return B2_pyra
    if (gen == "r'"): return r2_pyra
    if (gen == "l'"): return l2_pyra
    if (gen == "u'"): return u2_pyra
    if (gen == "b'"): return b2_pyra
    
    return 0



def buscarsol_pyra(g0, gens0, gens1, gens2):
    vertices = set() # inicializamos el conjunto de vertices
    aristas = [] # y también el de aristas
    vertices.add(g0) # añadimos nuestro elemento inicial
    tovisit = [(g0, [])]
    # tovisit es la lista de vértices que debemos visitar
    # para expandir el ``árbol'' 
    nodosg1 = 0 # un contador de nodos que llevamos en G1
    nodosg2 = 0 # un contador de nodos en G2
    hasenterG1 = False # Guardamos si ya entramos a G1
    hasenterG2 = False
    while tovisit: # mientras aun queden elementos por visitar
        # eliminamos el primer elemento de la lista y guardamos su valor
        actual, caminoactual = tovisit.pop(0) # (estado, giros hasta el estado)
        
        if G2_pyra.contains(actual):
            generatorstouse = gens2
            nodosg2+= 1
            #if (nodosg2 %1000 == 0):
                #print(nodosg2, " nodos en G2")
            if not hasenterG2:
                hasenterG2 = True
                #print("Entrando a G2")
                tovisit = [(actual, caminoactual)]
                vertices = set()
                vertices.add(actual)
        elif G1_pyra.contains(actual): # si nuestro estado está en G1
            generatorstouse = gens1 # usaremos los generadores de G1
            nodosg1+= 1 # y aumentamos el contador
            #if (nodosg1 %1000 == 0): 
                # pequeña alerta para llevar la cuenta de nodos
            #    print(nodosg1, " nodos en G1")
            if not hasenterG1: # si es la primera vez que entramos
                hasenterG1 = True
                #print("entrando en G1") # avisamos que ya entramos a G1
                tovisit = [(actual, caminoactual)] # ``podamos'' las ramas por 
                # visitar pues  solo nos interesa continuar la que ya entró a G1

                vertices = set() # reiniciamos el conjunto de vértices
                vertices.add(actual) # con el vértice que si llegó a G1
        else: # Si no estamos en G1
            generatorstouse = gens0 # usamos los generadores de G0
        
        # Para cada vértice que no hemos visitado
        for gen in generatorstouse: # iteramos por cada generador
            vecino = actual*gen # generamos vecinos
            nombregiro = namegen_pyra(gen) # Guardamos el nombre del giro que
            # identifica a este vecino

            # esta es la lista de movimientos que llevamos hasta este vecino
            nuevocamino = caminoactual + [nombregiro] 
            # Añadimos la nueva arista al conjunto
            aristas.append((actual, vecino, namegen(gen)))
            if vecino not in vertices: #si el vecino es nuevo
                vertices.add(vecino) # añadimos el vecino
                # y también en la lista de vecinos por visitar
                tovisit.append((vecino, nuevocamino)) 
            # si el vecino es la identidad
            if vecino.is_identity: # significa que el cubo está resuelto
                print("Resuelto")
                sol = ""
                for x in nuevocamino:
                    #print(type(x))
                    sol += x
                    sol += " "
                print("sol: ", sol) #imprimimos la solución
                return vertices, aristas

from sympy.combinatorics import Permutation, PermutationGroup

R_skewb = Permutation(2, 8, 11)(14, 20, 24)(18, 26, 16)(13, 17, 22)(15, 21, 25)
L_skewb = Permutation(3, 16, 20)(10, 24, 8)(6, 11, 26)(4, 9, 22)(7, 12, 23)
U_skewb = Permutation(1, 5, 19)(2, 6, 20)(3, 8, 18)(0, 4, 17)(10, 26, 14)
B_skewb = Permutation(1, 12, 15)(19, 7, 25)(5, 23, 21)(4, 22, 17)(20, 8, 26)

G0_skewb = PermutationGroup(R_skewb, L_skewb, U_skewb, B_skewb)
G1_skewb = PermutationGroup(R_skewb, U_skewb)

# giros inversos
u_skewb = U_skewb**-1
b_skewb = B_skewb**-1
r_skewb = R_skewb**-1
l_skewb = L_skewb**-1

generators_skewb = [U_skewb, R_skewb, L_skewb, B_skewb, u_skewb, r_skewb, l_skewb, b_skewb]
generators2_skewb = [U_skewb, R_skewb, u_skewb, r_skewb]

def genname_skewb(name_skewb):
    if name_skewb == "U":
        return U_skewb
    if name_skewb == "R":
        return R_skewb
    if name_skewb == "B":
        return B_skewb
    if name_skewb == "L":
        return L_skewb
    if name_skewb == "U'":
        return u_skewb
    if name_skewb == "R'":
        return r_skewb
    if name_skewb == "L'":
        return l_skewb
    if name_skewb == "B'":
        return b_skewb
    return 0
def namegen_skewb(gen_skewb):
    if gen_skewb == U_skewb:
        return "U"
    if gen_skewb == R_skewb:
        return "R"
    if gen_skewb == B_skewb:
        return "B"
    if gen_skewb == L_skewb:
        return "L"
    if gen_skewb == U_skewb**-1:
        return "U'"
    if gen_skewb == R_skewb**-1:
        return "R'"
    if gen_skewb == L_skewb**-1:
        return "L'"
    if gen_skewb == B_skewb**-1:
        return "B'"
    return 0


def buscarsol_skewb(g0_skewb, gens0_skewb, gens1_skewb):
    vertices_skewb = set()
    aristas_skewb = []
    vertices_skewb.add(g0_skewb)
    tovisit_skewb = [(g0_skewb, [])]

    nodosg1_skewb = 0
    hasenterG1_skewb = False

    while tovisit_skewb:
        actual_skewb, caminoactual_skewb = tovisit_skewb.pop(0)

        if G1_skewb.contains(actual_skewb):
            generatorstouse_skewb = gens1_skewb
            nodosg1_skewb += 1

            if nodosg1_skewb % 1000 == 0:
                print(nodosg1_skewb, " nodos en G1")

            if not hasenterG1_skewb:
                hasenterG1_skewb = True
                print("entrando en G1")

                tovisit_skewb = [(actual_skewb, caminoactual_skewb)]

                vertices_skewb = set()
                vertices_skewb.add(actual_skewb)
        else:
            generatorstouse_skewb = gens0_skewb

        for gen_skewb in generatorstouse_skewb:
            vecino_skewb = actual_skewb * gen_skewb
            nombregiro_skewb = namegen_skewb(gen_skewb)

            nuevocamino_skewb = caminoactual_skewb + [nombregiro_skewb]

            aristas_skewb.append(
                (actual_skewb, vecino_skewb, namegen_skewb(gen_skewb))
            )

            if vecino_skewb not in vertices_skewb:
                vertices_skewb.add(vecino_skewb)
                tovisit_skewb.append((vecino_skewb, nuevocamino_skewb))

            if vecino_skewb.is_identity:
                print("Resuelto")

                sol_skewb = ""
                for x_skewb in nuevocamino_skewb:
                    sol_skewb += x_skewb
                    sol_skewb += " "

                print("sol: ", sol_skewb)
                return vertices_skewb, aristas_skewb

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
    print("Ingrese 1 para realizar una solve de 3x3\nIngrese 2 para realizar una solve de 2x2\nIngrese 3 para realizar una solve de Pyraminx\nIngrese 4 para realizar una solve de Skewb\nIngrese 5 para abrir el archivo de configuración\nIngrese 6 para salir del programa")
    inp = input()
    if inp=="6": 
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
        print("Ingrese una mezcla de R, U, F, con cada movimiento separado por un espacio")
        mezclastr = input()
        partes = mezclastr.split(" ")
        mezclamoves = Rubik222()
        if not mezclastr == "":
            for i in partes:
                mezclamoves = mezclamoves*nametogen222(i)
        buscarsol(Permutation(mezclamoves.state), generators1, generators2)
    if inp == "3": #solve de Pyra
        print("Ingrese una mezcla de R, U, F, B, r, u, f, b, con cada movimiento separado por un espacio")
        mezclastr = input()
        mezclamoves = Permutation(list(range(36)))
        partes = mezclastr.split(" ")
        if not mezclastr == "":
            for i in partes:
                mezclamoves = mezclamoves*genname_pyra(i)
        buscarsol_pyra(mezclamoves, generators0_pyra, generators1_pyra, generators2_pyra)
    if inp == "4": #solve de Skewb
        print("Ingrese una mezcla de R, L, U, B, con cada movimiento separado por un espacio")
        mezclastr = input()
        mezclamoves = Permutation(list(range(27)))
        partes = mezclastr.split(" ")
        if not mezclastr == "":
            for i in partes:
                mezclamoves = mezclamoves*genname_skewb(i)
        buscarsol_skewb(mezclamoves, generators_skewb, generators2_skewb)
    if inp == "5": #entramos en la configuracion del programa
        URL = str(Path(__file__).resolve().parent) + "/config.json"
        try:
            with open(f'{URL}', 'r', encoding='utf-8') as file:
                colorconfig = json.load(file)
                #print(colorconfig)
        except FileNotFoundError:
            print("no existe el archivo de configuracion, creando uno...") 
            #print(configuration.bgcolorinicio)
        print("Seleccione que desea cambiar:")
        print(f'1) background-color-inicio (valor actual: rgb({colorconfig["background-color-inicio"]["r"]}, {colorconfig["background-color-inicio"]["g"]}, {colorconfig["background-color-inicio"]["b"]}))')
        print(f'2) background-color-principal (valor actual: rgb({colorconfig["background-color-principal"]["r"]}, {colorconfig["background-color-principal"]["g"]}, {colorconfig["background-color-principal"]["b"]}))')
        print(f'3) cube-step-speed (valor actual: {colorconfig["cube-step-speed"]})')
        print(f'4) Editar esquema de colores')
        option2 = input()
        if option2 not in {"1", "2", "3", "4"}: print("Opción no válida, volviendo al inicio")
        if option2 == "1": # el usuario quiere cambiar bgcolor inicio
            red = input("Indique el valor rojo del color (0-255): ")
            green = input("Indique el valor verde del color (0-255): ")
            blue = input("Indique el valor azul del color (0-255): ")
            colorconfig["background-color-inicio"]["r"] = int(red)
            colorconfig["background-color-inicio"]["g"] = int(green)
            colorconfig["background-color-inicio"]["b"] = int(blue)
            print("Escribiendo datos...")
            json_texto = json.dumps(colorconfig, indent=4, ensure_ascii=False)
            with open(URL, 'w', encoding='utf-8') as file:
                file.write(json_texto)
        if option2 == "2": # el usuario quiere cambiar bgcolor principal
            red = input("Indique el valor rojo del color (0-255): ")
            green = input("Indique el valor verde del color (0-255): ")
            blue = input("Indique el valor azul del color (0-255): ")
            colorconfig["background-color-principal"]["r"] = int(red)
            colorconfig["background-color-principal"]["g"] = int(green)
            colorconfig["background-color-principal"]["b"] = int(blue)
            print("Escribiendo datos...")
            json_texto = json.dumps(colorconfig, indent=4, ensure_ascii=False)
            with open(URL, 'w', encoding='utf-8') as file:
                file.write(json_texto)
        if option2 == "3": # el usuario quiere cambiar stepspeed
            speed = input("Ingrese la velocidad en segundos: ")
            colorconfig["cube-step-speed"] = float(speed)
            print("Escribiendo datos...")
            json_texto = json.dumps(colorconfig, indent=4, ensure_ascii=False)
            with open(URL, 'w', encoding='utf-8') as file:
                file.write(json_texto)
        if option2 == "4": # el usuario quiere cambiar el coloscheme :c
            redU = input("Indique el valor rojo del color para U (0-255): ")
            greenU = input("Indique el valor verde del color para U (0-255): ")
            blueU = input("Indique el valor azul del color para U (0-255): ")
            redL = input("Indique el valor rojo del color para L (0-255): ")
            greenL = input("Indique el valor verde del color para L (0-255): ")
            blueL = input("Indique el valor azul del color para L (0-255): ")
            redF = input("Indique el valor rojo del color para F (0-255): ")
            greenF = input("Indique el valor verde del color para F (0-255): ")
            blueF = input("Indique el valor azul del color para F (0-255): ")
            redR = input("Indique el valor rojo del color para R (0-255): ")
            greenR = input("Indique el valor verde del color para R (0-255): ")
            blueR = input("Indique el valor azul del color para R (0-255): ")
            redB = input("Indique el valor rojo del color para B (0-255): ")
            greenB = input("Indique el valor verde del color para B (0-255): ")
            blueB = input("Indique el valor azul del color para B (0-255): ")
            redD = input("Indique el valor rojo del color para D (0-255): ")
            greenD = input("Indique el valor verde del color para D (0-255): ")
            blueD = input("Indique el valor azul del color para D (0-255): ")
            colorconfig["cube-color-scheme"]["U"] = {
                "r": int(redU),
                "g": int(greenU),
                "b": int(blueU)
            }
            colorconfig["cube-color-scheme"]["L"] = {
                "r": int(redL),
                "g": int(greenL),
                "b": int(blueL)
            }
            colorconfig["cube-color-scheme"]["F"] = {
                "r": int(redF),
                "g": int(greenF),
                "b": int(blueF)
            }
            colorconfig["cube-color-scheme"]["R"] = {
                "r": int(redR),
                "g": int(greenR),
                "b": int(blueR)
            }
            colorconfig["cube-color-scheme"]["B"] = {
                "r": int(redB),
                "g": int(greenB),
                "b": int(blueB)
            }
            colorconfig["cube-color-scheme"]["D"] = {
                "r": int(redD),
                "g": int(greenD),
                "b": int(blueD)
            }
            print("Escribiendo datos...")
            json_texto = json.dumps(colorconfig, indent=4, ensure_ascii=False)
            with open(URL, 'w', encoding='utf-8') as file:
                file.write(json_texto)







