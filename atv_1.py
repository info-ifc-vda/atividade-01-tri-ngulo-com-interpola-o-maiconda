import glfw
from OpenGL.GL import *

p1 = (0.0, 0.0)
p2 = (1.0, 0.0)

p3_x = (p1[0] + p2[0]) / 2.0
largura_da_base = p2[0] - p1[0]
p3_y = p1[1] - largura_da_base
p3 = (p3_x, p3_y)

def init():
    glClearColor(1, 0.5, 1, 1)

def render():
    glClear(GL_COLOR_BUFFER_BIT)
    glPointSize(1.0)

    glBegin(GL_POINTS)
    glColor3f(0, 0, 1)

    alfa = 0.0
    passo = 0.001

    # Preenchimento

    while alfa <= 1.0:
        beta = 0.0
        while beta <= 1.0 - alfa:
            gama = 1.0 - alfa - beta
            glColor3f(alfa, beta, gama)

            x = alfa * p1[0] + beta * p2[0] + gama * p3[0]
            y = alfa * p1[1] + beta * p2[1] + gama * p3[1]

            glVertex2f(x, y)

            beta += passo
        alfa += passo

    # Borda
    # origem + t * (destino - origem)

    t = 0.0
    while t <= 1.0:
        x = p1[0] + t * (p2[0] - p1[0])
        y = p1[1] + t * (p2[1] - p1[1])
        glVertex2f(x, y)
        t += passo

    t = 0.0
    while t <= 1.0:
        x = p2[0] + t * (p3[0] - p2[0])
        y = p2[1] + t * (p3[1] - p2[1])
        glVertex2f(x, y)
        t += passo

    t = 0.0
    while t <= 1.0:
        x = p3[0] + t * (p1[0] - p3[0])
        y = p3[1] + t * (p1[1] - p3[1])
        glVertex2f(x, y)
        t += passo

    glEnd()

def main():
    glfw.init()
    window = glfw.create_window(800, 600, 'Triangulo', None, None)
    glfw.make_context_current(window)
    init()

    while not glfw.window_should_close(window):
        glfw.poll_events()
        render()
        glfw.swap_buffers(window)
    glfw.terminate()

if __name__ == "__main__" :
    main()