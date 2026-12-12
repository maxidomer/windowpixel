
import os


class ByteFile:

    def __init__(self, path):
        self.path = os.path.abspath(path)
        os.makedirs(os.path.dirname(self.path), exist_ok=True)

        if os.path.exists(self.path):
            with open(self.path, "rb") as f:
                self.data = bytearray(f.read())
        else:
            self.data = bytearray()
            with open(self.path, "wb") as f:
                f.write(b"")

    # Проверка адреса
    # Поддерживает DEC и HEX
    def _address(self, address):
        if not isinstance(address, int) or address < 1:
            raise IndexError("Address must be at least 1")

        return address - 1

    # Чтение байта
    def read(self, address):
        pos = self._address(address)

        if pos >= len(self.data):
            raise IndexError("Address outside file")

        return self.data[pos]

    # Чтение байта в HEX
    def read_hex(self, address):
        return f"0x{self.read(address):02X}"

    # Запись байта
    def write(self, address, value):
        pos = self._address(address)

        if not isinstance(value, int) or not 0 <= value <= 0xFF:
            raise ValueError("Value must be between 0x00 and 0xFF")

        if pos >= len(self.data):
            self.data.extend(b"\x00" * (pos + 1 - len(self.data)))

        self.data[pos] = value
        self._sync()

    # Чтение нескольких байтов
    def read_bytes(self, address, count):
        pos = self._address(address)

        if count < 0:
            raise ValueError("Invalid count")

        if pos + count > len(self.data):
            raise IndexError("Range outside file")

        return bytes(self.data[pos:pos + count])

    # Чтение нескольких байтов в HEX
    def read_hex_bytes(self, address, count):
        return " ".join(
            f"{b:02X}" for b in self.read_bytes(address, count)
        )

    # Запись нескольких байтов
    def write_bytes(self, address, values):
        pos = self._address(address)
        values = bytes(values)

        if pos > len(self.data):
            self.data.extend(b"\x00" * (pos - len(self.data)))

        end = pos + len(values)

        if end > len(self.data):
            self.data.extend(b"\x00" * (end - len(self.data)))

        self.data[pos:end] = values
        self._sync()

    # Вставка байтов
    def insert(self, address, values):
        pos = self._address(address)

        if pos > len(self.data):
            raise IndexError("Address outside file")

        self.data[pos:pos] = bytes(values)
        self._sync()

    # Удаление байтов
    def delete(self, address, count):
        pos = self._address(address)

        if count < 0 or pos + count > len(self.data):
            raise IndexError("Invalid range")

        del self.data[pos:pos + count]
        self._sync()

    # Поиск последовательности
    def find(self, values):
        values = bytes(values)

        if not values:
            raise ValueError("Empty search sequence")

        pos = self.data.find(values)
        return pos + 1 if pos != -1 else -1

    # Поиск всех совпадений
    def find_all(self, values):
        values = bytes(values)

        if not values:
            raise ValueError("Empty search sequence")

        results = []
        start = 0

        while True:
            pos = self.data.find(values, start)

            if pos == -1:
                break

            results.append(pos + 1)
            start = pos + 1

        return results

    # Замена последовательности
    def replace(self, old, new):
        old = bytes(old)
        new = bytes(new)

        if not old:
            raise ValueError("Empty search sequence")

        count = 0
        start = 0

        while True:
            pos = self.data.find(old, start)

            if pos == -1:
                break

            self.data[pos:pos + len(old)] = new
            start = pos + len(new)
            count += 1

        if count:
            self._sync()

        return count

    # Чтение 16-битного числа
    def read_int16(self, address, signed=False, endian="little"):
        return int.from_bytes(
            self.read_bytes(address, 2),
            endian,
            signed=signed
        )

    # Чтение 32-битного числа
    def read_int32(self, address, signed=False, endian="little"):
        return int.from_bytes(
            self.read_bytes(address, 4),
            endian,
            signed=signed
        )

    # Запись 16-битного числа
    def write_int16(self, address, value, signed=False, endian="little"):
        self.write_bytes(
            address,
            value.to_bytes(2, endian, signed=signed)
        )

    # Запись 32-битного числа
    def write_int32(self, address, value, signed=False, endian="little"):
        self.write_bytes(
            address,
            value.to_bytes(4, endian, signed=signed)
        )

    # HEX-дамп
    def hex(self, address=1, count=32):
        return self.read_hex_bytes(address, count)

    # Размер файла
    def size(self):
        return len(self.data)

    # Очистка
    def clear(self):
        self.data.clear()
        self._sync()

    # Получение данных
    def get_data(self):
        return self.data

    # Полная замена данных
    def set_data(self, values):
        self.data = bytearray(values)
        self._sync()

    # Копирование в другой файл
    def copy(self, path):
        target = os.path.abspath(path)

        os.makedirs(os.path.dirname(target), exist_ok=True)

        with open(target, "wb") as f:
            f.write(self.data)

        return target

    # Автоматическая синхронизация с диском
    def _sync(self):
        with open(self.path, "wb") as f:
            f.write(self.data)


def open_file(path):
    return ByteFile(path)
