"""
pixelsound.py — звуковая библиотека для windowpixel.

Зависимость: pygame.
Позволяет воспроизводить аудиофайлы и генерировать непрерывный синусоидальный тон.
"""

import math
import os
import array
import pygame


_channel = None
_tone_sound = None
_tone_active = False
_sample_rate = 44100


def init(sample_rate=44100, buffer=512):
    """Инициализирует аудиомикшер Pygame, если он ещё не запущен."""
    global _sample_rate

    if not isinstance(sample_rate, int) or sample_rate <= 0:
        raise ValueError("sample_rate должен быть положительным целым числом")

    if not pygame.mixer.get_init():
        pygame.mixer.init(
            frequency=sample_rate,
            size=-16,
            channels=1,
            buffer=buffer
        )

    mixer_info = pygame.mixer.get_init()
    _sample_rate = mixer_info[0]
    return mixer_info


def _get_channel():
    global _channel

    if not pygame.mixer.get_init():
        init()

    if _channel is None:
        _channel = pygame.mixer.find_channel()

    if _channel is None:
        _channel = pygame.mixer.find_channel(force=True)

    return _channel


def play_tone(frequency, volume=0.5):
    """
    Запускает непрерывный синусоидальный тон.

    frequency — частота в Гц.
    volume — громкость от 0.0 до 1.0.
    Для остановки вызови stop_tone() или stop().
    """
    global _tone_sound, _tone_active

    if not isinstance(frequency, (int, float)) or frequency <= 0:
        raise ValueError("frequency должна быть положительным числом")
    if not 0.0 <= volume <= 1.0:
        raise ValueError("volume должна находиться в диапазоне от 0.0 до 1.0")

    if not pygame.mixer.get_init():
        init()

    sample_rate = pygame.mixer.get_init()[0]
    if frequency >= sample_rate / 2:
        raise ValueError("Частота должна быть ниже частоты Найквиста")

    # Генерируем целое число периодов, чтобы стык повторяющегося сигнала
    # был максимально близок к нулевой фазе.
    cycles = max(1, round(frequency / 10))
    sample_count = max(2, round(sample_rate * cycles / frequency))
    samples = array.array(
        "h",
        (
            int(32767 * math.sin(2.0 * math.pi * frequency * i / sample_rate))
            for i in range(sample_count)
        )
    )

    _tone_sound = pygame.mixer.Sound(buffer=samples.tobytes())
    _tone_sound.set_volume(float(volume))

    channel = _get_channel()
    channel.stop()
    channel.play(_tone_sound, loops=-1)
    _tone_active = True
    return channel


def tone(frequency, volume=0.5):
    """Короткий псевдоним play_tone()."""
    return play_tone(frequency, volume)


def stop_tone():
    """Останавливает текущий тон, если он запущен."""
    global _tone_active
    if _channel is not None and _tone_active:
        _channel.stop()
    _tone_active = False


def play(path, volume=1.0, loops=0, maxtime=0, fade_ms=0):
    global _tone_active
    """
    Воспроизводит аудиофайл через pygame.mixer.

    path — путь к WAV, OGG или другому поддерживаемому Pygame формату.
    volume — громкость от 0.0 до 1.0.
    loops — число повторов; 0 = один раз, -1 = бесконечно.
    maxtime — ограничение длительности в миллисекундах; 0 = без ограничения.
    fade_ms — плавное появление звука в миллисекундах.
    """
    if not isinstance(path, (str, os.PathLike)):
        raise TypeError("path должен быть строкой или os.PathLike")
    if not 0.0 <= volume <= 1.0:
        raise ValueError("volume должна находиться в диапазоне от 0.0 до 1.0")
    if not isinstance(loops, int) or loops < -1:
        raise ValueError("loops должен быть целым числом не меньше -1")
    if maxtime < 0 or fade_ms < 0:
        raise ValueError("maxtime и fade_ms не могут быть отрицательными")

    if not pygame.mixer.get_init():
        init()

    sound = pygame.mixer.Sound(os.fspath(path))
    sound.set_volume(float(volume))

    channel = _get_channel()
    channel.stop()
    channel.play(sound, loops=loops, maxtime=int(maxtime), fade_ms=int(fade_ms))
    _tone_active = False
    return channel


def set_volume(volume):
    """Меняет громкость текущего воспроизведения (от 0.0 до 1.0)."""
    if not 0.0 <= volume <= 1.0:
        raise ValueError("volume должна находиться в диапазоне от 0.0 до 1.0")
    if _channel is not None:
        _channel.set_volume(float(volume))


def pause():
    """Приостанавливает текущее воспроизведение."""
    if _channel is not None:
        _channel.pause()


def unpause():
    """Продолжает приостановленное воспроизведение."""
    if _channel is not None:
        _channel.unpause()


def stop():
    """Останавливает текущее воспроизведение — тон или файл."""
    global _tone_active
    if _channel is not None:
        _channel.stop()
    _tone_active = False


def is_playing():
    """Возвращает True, если управляемый библиотекой канал воспроизводит звук."""
    return _channel is not None and _channel.get_busy()
