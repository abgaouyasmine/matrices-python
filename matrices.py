
import copy
A=[[1,2],[3,4]]
B=[[1,2,3],[0,-1,2],[1,1,2]]
C=[[0,1,2],[2,2,4],[1,2,3]]
D=[[0,1,2,1,0,0],[2,2,4,0,1,0],[1,2,3,0,0,1]]

def det2(T):
    return ((T[0][0])*(T[1][1]))-((T[0][1])*(T[1][0]))

def inverse2(T):
    return (1/det2(T)*T[1][1]), 1/det2(T)*(-T[0][1]), 1/det2(T)*(-T[1][0]), 1/det2(T)*(T[0][0])

def Tmligne(T,i):
    T.pop(i-1)
    return T

def Tmcolonne(T,j):
    for i in range(3):
        T[i].pop(j-1)
    return T

def comatrice(T,i,j):
    T = Tmcolonne(T, j)
    T = Tmligne(T, i)
    return T

def det3(T):
    T1 = copy.deepcopy(T)
    T2 = copy.deepcopy(T)
    T3 = copy.deepcopy(T)
    cm1 = comatrice(T1, 1, 1)
    cm2 = comatrice(T2, 1, 2)
    cm3 = comatrice(T3, 1, 3)
    return (T[0][0]*det2(cm1)-(T[0][1])*det2(cm2)+(T[0][2])*det2(cm3))

def echange(T,i,j):
    T[i-1], T[j-1] = T[j-1], T[i-1]
    return T

def mutliligne(T, i, k):
    for u in range(3):
        (T[i-1][u]) *= k
    return T

def mutlilignev2(T, i, k):
    for u in range(6):
        (T[i-1][u]) *= k
    return T

def CLligne(T,i,j,k):
    for u in range(3):
        T[i-1][u] -= (T[j-1][u])*k
    return T

def CLligneV2(T,i,j,k):
    for u in range(6):
        T[i-1][u] -= (T[j-1][u])*k
    return T

def inverse3(T):
    if(T[0][0]==0):
        for u in range(3):
            if(T[u][0] == 0):
                pass
            else:
                echange(T, 1, u+1)
                break
    if(T[0][0] != 1):
        mutlilignev2(T, 1, 1/T[0][0])
    if(T[1][0] == 0 and T[2][0] == 0):
        pass
    else:
        CLligneV2(T,2,1,T[1][0])
        CLligneV2(T,3,1,T[2][0])
    if(T[1][1] == 0):
        echange(T,2,3)
    if(T[1][1] != 1):
        mutlilignev2(T, 2, 1/T[1][1])
    if(T[2][1] == 0):
        pass
    else:
        CLligneV2(T,3,2,T[2][1])
    if(T[2][2] == 1):
        pass
    else:
        mutlilignev2(T, 3, 1/T[2][2])
    if(T[1][2] == 0):
        pass
    else:
        CLligneV2(T,2,3,T[1][2])
    if(T[0][1] == 0):
        pass
    else:
        CLligneV2(T,1,2,T[0][1])
    if(T[0][2] == 0):
        pass
    else:
        CLligneV2(T,1,3,T[0][2])
    return [
    [T[0][3], T[0][4], T[0][5]],
    [T[1][3], T[1][4], T[1][5]],
    [T[2][3], T[2][4], T[2][5]],
]
    



print(det2(A))
print(inverse2(A))
# print(Tmligne(B, 3))
# print(Tmcolonne(B, 2))
# print(comatrice(B, 1, 3))
# print(det3(B))
# print(echange(C, 1, 2))
# print(mutliligne(C, 2, -2))
# print(CLligne(C,2,1,2))
print(inverse3(D))