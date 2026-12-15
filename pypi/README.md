# WindowPixel — пакеты для PyPI

Здесь находятся отдельные копии модулей WindowPixel, подготовленные для сборки и публикации на PyPI.

## Пакеты

| Модуль Python | Имя пакета PyPI |
|---|---|
| `pixelcore` | `windowpixel-core` |
| `pixeldraw` | `windowpixel-draw` |
| `pixelbyte` | `windowpixel-byte` |
| `pixelinput` | `windowpixel-input` |
| `pixelsound` | `windowpixel-sound` |

## Сборка одного пакета

Открой терминал в папке нужного модуля, например `pypi/pixelcore`:

```powershell
py -3.13 -m pip install --upgrade build twine
py -3.13 -m build
```

После сборки появится папка `dist` с файлами `.whl` и `.tar.gz`.

## Проверка и загрузка

Сначала проверь пакет:

```powershell
py -3.13 -m twine check dist/*
```

Затем загрузи его:

```powershell
py -3.13 -m twine upload dist/*
```

Для загрузки потребуется аккаунт PyPI и API-токен. Не публикуй токен в репозитории и не добавляй его в исходный код.

## Важный порядок публикации

Из-за зависимостей сначала публикуй:

1. `windowpixel-core`
2. `windowpixel-byte`
3. `windowpixel-draw`
4. `windowpixel-input`
5. `windowpixel-sound`

Перед первой публикацией проверь, что имена пакетов свободны на PyPI. Версия сейчас выставлена `0.1.0`; перед повторной публикацией её нужно увеличить в соответствующем `pyproject.toml`.

Исходники скопированы из папки `libs/` репозитория. Эти копии предназначены для упаковки и публикации; оригинальная папка `libs/` не изменяется.
