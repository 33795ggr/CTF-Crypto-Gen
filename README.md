# CTF Crypto Challenge Generator & Solver

## Описание (RU)
Этот проект предназначен для генерации и решения легких криптографических задач. Он включает в себя два основных скрипта: генератор для создания зашифрованных флагов и решатель для их расшифровки.

### Возможности
1. Шифр Цезаря: Случайный сдвиг (1-25).
2. ROT13: Фиксированный сдвиг на 13 позиций.
3. Шифр Виженера: Использование случайного кодового слова (5-8 символов).
4. XOR: Однобайтовое исключающее ИЛИ (результат выводится в формате HEX).

### Требования
- Python 3.6 или выше.
- Внешние библиотеки не требуются.

### Использование генератора (generate_challenge.py)
Скрипт поддерживает два режима работы:
1. Интерактивный режим: запустите файл без аргументов, и программа предложит ввести текст и выбрать тип шифра.
   Команда: python generate_challenge.py
2. Режим командной строки:
   Команда: python generate_challenge.py --flag "текст" --type [тип]

После работы скрипт выведет:
- Тип шифра и использованный ключ.
- Зашифрованный текст.
- Готовую команду для вставки в терминал, которая автоматически расшифрует этот текст через solve_challenge.py.

### Использование решателя (solve_challenge.py)
Скрипт принимает зашифрованный текст, тип алгоритма и ключ.
Команда: python solve_challenge.py --text "текст" --type caesar --key 5

---

## Description (EN)
This project is designed for generating and solving light cryptographic challenges. It consists of two main scripts: a generator for creating encrypted flags and a solver for decrypting them.

### Features
1. Caesar Cipher: Random shift (1-25).
2. ROT13: Fixed 13-position shift.
3. Vigenere Cipher: Using a random keyword (5-8 characters).
4. XOR: Single-byte XOR operation (output is provided in HEX format).

### Requirements
- Python 3.6 or higher.
- No external libraries required.

### Using the Generator (generate_challenge.py)
The script supports two modes:
1. Interactive Mode: run the file without arguments, and the program will prompt you to enter the text and choose the cipher type.
   Command: python generate_challenge.py
2. Command Line Mode:
   Command: python generate_challenge.py --flag "text" --type [type]

After execution, the script outputs:
- The cipher type and the key used.
- The encrypted text.
- A ready-to-use verification command that can be pasted into the terminal to decrypt the text via solve_challenge.py.

### Using the Solver (solve_challenge.py)
The script accepts encrypted text, algorithm type, and a key.
Command: python solve_challenge.py --text "text" --type caesar --key 5

---

## Примеры / Examples

### Russian
1. Запуск генератора: 
   python generate_challenge.py --flag "flag{test_crypto}" --type caesar
2. Вывод: 
   ЗАШИФРОВАННЫЙ ТЕКСТ: hncit{vguv_etarvq}
   КОМАНДА ДЛЯ ПРОВЕРКИ: python solve_challenge.py --text "hncit{vguv_etarvq}" --type caesar --key 2
3. Расшифровка:
   Вставьте полученную команду в терминал для получения исходного флага.

### English
1. Run generator: 
   python generate_challenge.py --flag "flag{test_crypto}" --type vigenere
2. Output:
   ENCRYPTED TEXT: nzoi{mtye_qdkvze}
   VERIFICATION COMMAND: python solve_challenge.py --text "nzoi{mtye_qdkvze}" --type vigenere --key abcd
3. Decryption:
   Paste the generated command into the terminal to retrieve the original flag.