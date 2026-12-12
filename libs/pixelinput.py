
import pygame
import pixelcore as px


def mouse_window_pos():
    return pygame.mouse.get_pos()

def mouse_pos():
    mx, my = pygame.mouse.get_pos()
    sw, sh = px.get_screen().get_size()
    cw, ch = px.canvas_size()

    return (
        int(mx * cw / max(1, sw)),
        int(my * ch / max(1, sh))
    )

def mouse_down(button=1):
    return pygame.mouse.get_pressed()[button - 1]

def mouse_pressed(button=1):
    return mouse_down(button)

def mouse_clicked(button=1):
    return any(
        e.type == pygame.MOUSEBUTTONDOWN and e.button == button
        for e in px.events()
    )

def mouse_released(button=1):
    return any(
        e.type == pygame.MOUSEBUTTONUP and e.button == button
        for e in px.events()
    )

def mouse_moved():
    return any(e.type == pygame.MOUSEMOTION for e in px.events())

def mouse_wheel():
    return sum(
        e.y for e in px.events()
        if e.type == pygame.MOUSEWHEEL
    )

def key_pressed(key):
    if isinstance(key, str):
        key = pygame.key.key_code(key)

    return any(
        e.type == pygame.KEYDOWN and e.key == key
        for e in px.events()
    )

def key_released(key):
    if isinstance(key, str):
        key = pygame.key.key_code(key)

    return any(
        e.type == pygame.KEYUP and e.key == key
        for e in px.events()
    )

def key_down(key):
    if isinstance(key, str):
        key = pygame.key.key_code(key)

    return pygame.key.get_pressed()[key]

def swipe():
    events = px.events()

    start = None
    result = None

    for e in events:
        if e.type == pygame.MOUSEBUTTONDOWN and e.button == 1:
            start = e.pos

        elif e.type == pygame.MOUSEBUTTONUP and e.button == 1 and start:
            end = e.pos
            dx = end[0] - start[0]
            dy = end[1] - start[1]

            if abs(dx) + abs(dy) >= 20:
                if abs(dx) > abs(dy):
                    direction = "right" if dx > 0 else "left"
                else:
                    direction = "down" if dy > 0 else "up"

                result = direction

            start = None

    return result

def mouse_inside():
    mx, my = mouse_pos()
    w, h = px.canvas_size()

    return 0 <= mx < w and 0 <= my < h
