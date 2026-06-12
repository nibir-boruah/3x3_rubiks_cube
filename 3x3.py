W = [['W' for _ in range(3)] for _ in range(3)]
G = [['G' for _ in range(3)] for _ in range(3)]
R = [['R' for _ in range(3)] for _ in range(3)]
B = [['B' for _ in range(3)] for _ in range(3)]
O = [['O' for _ in range(3)] for _ in range(3)]
Y = [['Y' for _ in range(3)] for _ in range(3)]
X = [['X' for _ in range(3)] for _ in range(3)]   # This is a placeholder

def show_cube():

    for i in range(3):
        print(' ' * 7, end='')
        for j in range(3):
            print(W[i][j], end=' ')
        print()
    for i in range(3):
        for j in range(3):
            print(O[i][j], end=' ')
        print(' ', end='')
        for j in range(3):
            print(G[i][j], end=' ')
        print(' ', end='')
        for j in range(3):
            print(R[i][j], end=' ')
        print(' ', end='')
        for j in range(3):
            print(B[i][j], end=' ')
        print()
    for i in range(3):
        print(' ' * 7, end='')
        for j in range(3):
            print(Y[i][j], end=' ')
        print()
def rot_face(K):
    X[0][0] = K[0][0]
    X[0][1] = K[0][1]
    K[0][0] = K[2][0]
    K[0][1] = K[1][0]
    K[2][0] = K[2][2]
    K[1][0] = K[2][1]
    K[2][2] = K[0][2]
    K[2][1] = K[1][2]
    K[0][2] = X[0][0]
    K[1][2] = X[0][1]

def rotation(face):
    if face.upper() == 'W':
        for i in range(3):
            X[0][i] = G[0][i]
            G[0][i] = R[0][i]
            R[0][i] = B[0][i]
            B[0][i] = O[0][i]
            O[0][i] = X[0][i]
        rot_face(W)
    elif face.upper() == 'G':
        for i in range(3):
            X[2][i] = W[2][i]
            W[2][i] = O[2-i][2]
            O[2 - i][2] = Y[0][2 - i]
            Y[0][2 - i] = R[i][0]
            R[i][0] = X[2][i]
        rot_face(G)
    elif face.upper() == 'R':
        for i in range(3):
            X[i][2] = W[i][2]
            W[i][2] = G[i][2]
            G[i][2] = Y[i][2]
            Y[i][2] = B[2 - i][0]
            B[2 - i][0] = X[i][2]
        rot_face(R)
    elif face.upper() == 'B':
        for i in range(3):
            X[0][i] = W[0][i]
            W[0][i] = R[i][2]
            R[i][2] = Y[2][2 - i]
            Y[2][2 - i] = O[2 - i][0]
            O[2 - i][0] = X[0][i]
        rot_face(B)
    elif face.upper() == 'O':
        for i in range(3):
            X[i][0] = W[i][0]
            W[i][0] = B[2 - i][2]
            B[2 - i][2] = Y[i][0]
            Y[i][0] = G[i][0]
            G[i][0] = X[i][0]
        rot_face(O)
    elif face.upper() == 'Y':
        for i in range(3):
            X[2][i] = G[2][i]
            G[2][i] = O[2][i]
            O[2][i] = B[2][i]
            B[2][i] = R[2][i]
            R[2][i] = X[2][i]
        rot_face(Y)

while True:
    show_cube()
    face = input('Enter the face to rotate (W, G, R, B, O, Y) or "exit" to quit: ')
    if face.upper() == 'EXIT':
        break
    elif face.upper() in ['W', 'G', 'R', 'B', 'O', 'Y']:
        rotation(face)
    else:
        print('Invalid input. Please enter a valid face or "exit".')
