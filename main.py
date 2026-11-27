import glfw
from OpenGL.GL import *
from OpenGL.GLU import *
import math
import time

NUM_DISKS = 12
R_MIN = 0.15
R_STEP = 0.18
SEGMENTS = 64

g_time = 0.0

def draw_disk(r, z, cr, cg, cb):
    glBegin(GL_TRIANGLE_FAN)
    glColor3f(cr, cg, cb)
    glVertex3f(0.0, 0.0, z)
    for i in range(SEGMENTS + 1):
        angle = 2.0 * math.pi * i / SEGMENTS
        glColor3f(cr * 0.7, cg * 0.7, cb * 0.7)
        glVertex3f(r * math.cos(angle), r * math.sin(angle), z)
    glEnd()

def main():
    global g_time

    if not glfw.init():
        return

    window = glfw.create_window(800, 600, "Funnel / Воронка", None, None)
    if not window:
        glfw.terminate()
        return

    glfw.make_context_current(window)
    glfw.swap_interval(1)

    glEnable(GL_DEPTH_TEST)
    glClearColor(0.05, 0.05, 0.08, 1.0)

    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluPerspective(45.0, 800.0 / 600.0, 0.1, 100.0)
    glMatrixMode(GL_MODELVIEW)

    last_time = time.time()

    while not glfw.window_should_close(window):
        current_time = time.time()
        g_time += current_time - last_time
        last_time = current_time

        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
        glLoadIdentity()

        gluLookAt(0.0, -3.0, 1.5,
                  0.0,  0.0, -0.5,
                  0.0,  0.0, 1.0)

        depth_scale = 1.0 + 0.6 * math.sin(g_time * 1.3)

        for i in range(NUM_DISKS):
            t = i / (NUM_DISKS - 1)
            r = R_MIN + R_STEP * i
            z = -t * depth_scale

            phase = g_time * 2.0 + i * 0.35
            cr = 0.5 + 0.5 * math.sin(phase)
            cg = 0.5 + 0.5 * math.sin(phase + 2.094)
            cb = 0.5 + 0.5 * math.sin(phase + 4.188)

            draw_disk(r, z, cr, cg, cb)

        glfw.swap_buffers(window)
        glfw.poll_events()

    glfw.terminate()

if __name__ == "__main__":
    main()