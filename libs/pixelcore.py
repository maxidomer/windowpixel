
import pygame
import sys

pygame.init()

_window_size = (500, 1000)
_canvas_size = (50, 100)

screen = None
canvas = None
clock = pygame.time.Clock()
_alive = True
_events = []

def init(width=500, height=1000, canvas_size=(50, 100), title="Pixel Window", fps=60):
    global screen, canvas, _window_size, _canvas_size, _alive, _fps

    _window_size = (width, height)
    _canvas_size = tuple(canvas_size)
    _fps = fps
    _alive = True

    screen = pygame.display.set_mode(_window_size, pygame.RESIZABLE)
    pygame.display.set_caption(title)

    canvas = pygame.Surface(_canvas_size)
    canvas.fill((0, 0, 0))
    return canvas

def pixeldraw(x, y, r, g, b):
    if 0 <= int(x) < canvas.get_width() and 0 <= int(y) < canvas.get_height():
        canvas.set_at((int(x), int(y)), (r, g, b))

def pixelget(x, y):
    if 0 <= int(x) < canvas.get_width() and 0 <= int(y) < canvas.get_height():
        return canvas.get_at((int(x), int(y)))[:3]
    return None

def clear(r=0, g=0, b=0):
    canvas.fill((r, g, b))

def resize_window(width, height):
    global screen, _window_size
    _window_size = (int(width), int(height))
    screen = pygame.display.set_mode(_window_size, pygame.RESIZABLE)

def resize_canvas(width, height):
    global canvas, _canvas_size
    _canvas_size = (int(width), int(height))
    canvas = pygame.Surface(_canvas_size)
    canvas.fill((0, 0, 0))

def window_size():
    return screen.get_size()

def canvas_size():
    return canvas.get_size()

def running():
    return _alive

def update():
    global _alive, _events, screen

    _events = pygame.event.get()

    for event in _events:
        if event.type == pygame.QUIT:
            _alive = False

        elif event.type == pygame.VIDEORESIZE:
            screen = pygame.display.get_surface()

    sw, sh = screen.get_size()

    scaled = pygame.transform.scale(
        canvas,
        (max(1, sw), max(1, sh))
    )

    screen.blit(scaled, (0, 0))
    pygame.display.flip()
    clock.tick(_fps)

def events():
    return _events

def get_canvas():
    return canvas

def get_screen():
    return screen

def quit():
    global _alive
    _alive = False
    pygame.quit()
    sys.exit()


def writepixelindex(x, y, w, h, i, r, g, b):
    pixel_index = int(i)

    px = x + pixel_index % w
    py = y + pixel_index // w

    if py >= y + h:
        return

    pixeldraw(px, py, r, g, b)

