
import pygame
import pixelcore as pxc,pixelbyte as pxb


def line(x1, y1, x2, y2, color, width=1):
    pygame.draw.line(pxc.get_canvas(), color,
                     (x1, y1), (x2, y2), width)

def rect(x, y, w, h, color, filled=True, width=1):
    pygame.draw.rect(
        pxc.get_canvas(),
        color,
        (x, y, w, h),
        0 if filled else width
    )

def oval(x, y, w, h, color, filled=True, width=1):
    pygame.draw.ellipse(
        pxc.get_canvas(),
        color,
        (x, y, w, h),
        0 if filled else width
    )

def circle(x, y, radius, color, filled=True, width=1):
    pygame.draw.circle(
        pxc.get_canvas(),
        color,
        (x, y),
        radius,
        0 if filled else width
    )

def polygon(points, color, filled=True):
    if filled:
        pygame.draw.polygon(pxc.get_canvas(), color, points)
    else:
        pygame.draw.polygon(pxc.get_canvas(), color, points, 1)

def fill(x, y, color):
    surface = pxc.get_canvas()
    x, y = int(x), int(y)

    w, h = surface.get_size()

    if not (0 <= x < w and 0 <= y < h):
        return

    target = surface.get_at((x, y))[:3]
    color = tuple(color[:3])

    if target == color:
        return

    stack = [(x, y)]

    while stack:
        cx, cy = stack.pop()

        if not (0 <= cx < w and 0 <= cy < h):
            continue

        if surface.get_at((cx, cy))[:3] != target:
            continue

        left = cx

        while left > 0 and surface.get_at((left - 1, cy))[:3] == target:
            left -= 1

        right = cx

        while right < w - 1 and surface.get_at((right + 1, cy))[:3] == target:
            right += 1

        for px_x in range(left, right + 1):
            surface.set_at((px_x, cy), color)

            if cy > 0 and surface.get_at((px_x, cy - 1))[:3] == target:
                stack.append((px_x, cy - 1))

            if cy < h - 1 and surface.get_at((px_x, cy + 1))[:3] == target:
                stack.append((px_x, cy + 1))

def clear(r=0, g=0, b=0):
    pxc.clear(r, g, b)

def char(x, y, nameoffile, indxinfile=0, overlapdelete=False):

    file = pxb.open_file(nameoffile)
    fileindex = (indxinfile // 257) * 770 + 1
    if fileindex == 0:
        fileindex = 1
    w = file.read(fileindex)
    h = file.read(fileindex+1)
    rh = w * h * 3
    for i in range(fileindex, fileindex + rh, 3):
        indx = (i - fileindex) // 3

        r = file.read(i+2)
        g = file.read(i+3)
        b = file.read(i+4)
        if overlapdelete:
            pxc.writepixelindex(x, y, w, h, indx, r, g, b)
        else:
            if r != 0 or g != 0 or b != 0:
                pxc.writepixelindex(x, y, w, h, indx, r, g, b)
