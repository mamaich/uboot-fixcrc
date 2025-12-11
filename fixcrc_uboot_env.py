import zlib
import struct
import sys
import os

def update_crc32_in_file(filename):
    """
    Обрабатывает файл:
    - Если размер меньше 65536 байт — дополняет нулями до 65536 байт.
    - Если размер больше 65536 байт — выдаёт ошибку и завершает работу.
    - Если размер ровно 65536 байт — продолжает работу.
    
    Вычисляет CRC32 содержимого, начиная с 5-го байта (пропуская первые 4 байта).
    Записывает полученный CRC32 (4 байта, little-endian, unsigned) в первые 4 байта файла.
    """
    target_size = 65536
    current_size = os.path.getsize(filename)
    
    if current_size > target_size:
        print(f"Error: File '{filename}' is larger than {target_size} bytes ({current_size} bytes).")
        sys.exit(1)
    
    # Открываем файл в режиме чтения/записи бинарных данных
    with open(filename, 'r+b') as f:
        if current_size < target_size:
            # Дополняем файл нулевыми байтами до нужного размера
            bytes_to_add = target_size - current_size
            f.seek(0, os.SEEK_END)  # переходим в конец файла
            f.write(b'\x00' * bytes_to_add)
            print(f"File padded with {bytes_to_add} zero bytes to reach {target_size} bytes.")
        
        # Теперь файл гарантированно имеет размер 65536 байт
        # Читаем данные начиная с 5-го байта (позиция 4)
        f.seek(4)
        data = f.read(target_size - 4)  # читаем ровно 65532 байта
        
        # Вычисляем CRC32
        crc = zlib.crc32(data) & 0xFFFFFFFF
        
        # Записываем CRC32 в первые 4 байта (little-endian)
        f.seek(0)
        f.write(struct.pack('<I', crc))
    
    print(f"CRC32 successfully calculated and written: 0x{crc:08X}")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python fixcrc_uboot_env.py <filename>")
        sys.exit(1)
    
    update_crc32_in_file(sys.argv[1])
