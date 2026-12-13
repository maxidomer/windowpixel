# Библиотеки windowpixel

Все модули находятся в этой папке. Добавь папку `libs` в пути импорта Python или помести файлы библиотек рядом со своим проектом.

## pixelcore.py
Ядро Pygame: создание окна и холста, отрисовка пикселей, обновление экрана и обработка событий. Основные функции: `init()`, `pixeldraw()`, `pixelget()`, `clear()`, `resize_window()`, `resize_canvas()`, `update()`, `running()`, `events()`, `writepixelindex()`, `quit()`.

## pixeldraw.py
Графические функции: `line()`, `rect()`, `oval()`, `circle()`, `polygon()`, `fill()`, `clear()`, `char()`. Для работы с файлами символов использует `pixelbyte.py`.

## pixelbyte.py
Работа с бинарными файлами через класс `ByteFile`: чтение и запись байтов, HEX, вставка, удаление, поиск, замена, чтение чисел, копирование и очистка. Адреса начинаются с 1.

## pixelinput.py
Ввод с мыши и клавиатуры: координаты курсора, нажатия и отпускания кнопок, прокрутка колеса, клавиши и направление жеста. События берутся из последнего вызова `pixelcore.update()`.

## pixelsound.py
Звуковая библиотека на Pygame Mixer:
- `init(sample_rate=44100, buffer=512)` — инициализация аудиомикшера.
- `play_tone(frequency, volume=0.5)` / `tone()` — непрерывный синусоидальный тон.
- `stop_tone()` — остановка тона.
- `play(path, volume=1.0, loops=0, maxtime=0, fade_ms=0)` — воспроизведение аудиофайла.
- `set_volume()`, `pause()`, `unpause()`, `stop()`, `is_playing()` — управление воспроизведением.

Пример:
```python
import pixelsound as pxs

pxs.init()
pxs.play_tone(440)
# ...
pxs.stop_tone()
pxs.play("sound.wav", volume=0.8)
```

Для полного описания функций смотри корневой `README.md`.
