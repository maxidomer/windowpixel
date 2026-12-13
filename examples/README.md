# Примеры windowpixel

В этой папке находятся примеры использования библиотек проекта.

## Звук

Создай файл `examples/sound.py` или запусти следующий код из папки проекта:

```python
import time
import pixelsound as pxs

pxs.init()

# Синусоидальный тон 440 Гц на 1 секунду
pxs.play_tone(440)
time.sleep(1)
pxs.stop_tone()

# Воспроизведение файла
pxs.play("resourses/sound.wav", volume=0.8)

# Для бесконечного повтора файла используй loops=-1:
# pxs.play("resourses/music.ogg", loops=-1)
# pxs.stop()
```

## Графика

Смотри `main.py` — пример использования pixelcore и pixeldraw для вывода символов из файла шрифта.

Запускать примеры нужно из корневой папки проекта, чтобы импорты библиотек и относительные пути к ресурсам находились корректно.
