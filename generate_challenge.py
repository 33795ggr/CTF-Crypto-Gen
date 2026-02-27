import argparse
import random
import string
import sys

def caesar_cipher(text, shift, encrypt=True):
    result = ""
    shift = shift if encrypt else -shift
    for char in text:
        if char.isalpha():
            start = ord('a') if char.islower() else ord('A')
            result += chr((ord(char) - start + shift) % 26 + start)
        else:
            result += char
    return result

def vigenere_cipher(text, key, encrypt=True):
    result = ""
    key = key.lower()
    key_index = 0
    for char in text:
        if char.isalpha():
            start = ord('a') if char.islower() else ord('A')
            shift = ord(key[key_index % len(key)]) - ord('a')
            if not encrypt: shift = -shift
            result += chr((ord(char) - start + shift) % 26 + start)
            key_index += 1
        else:
            result += char
    return result

def xor_cipher(text, key):
    return "".join(chr(ord(c) ^ key) if c.isalpha() else c for c in text)

def run_interactive():
    print("\n--- 🛠 CTF CHALLENGE GENERATOR (МЕНЮ) ---")
    flag = input("[?] Введите текст флага (например, flag{test}): ")
    print("\nВыберите тип шифра:")
    print("1. Caesar (Цезарь)")
    print("2. ROT13")
    print("3. Vigenere (Виженер)")
    print("4. XOR (Однобайтовый)")
    
    choice = input("\n[>] Ваш выбор (1-4): ")
    types = {"1": "caesar", "2": "rot13", "3": "vigenere", "4": "xor"}
    return flag, types.get(choice, "caesar")

def main():
    # Если аргументов нет, запускаем меню
    if len(sys.argv) == 1:
        flag, cipher_type = run_interactive()
    else:
        parser = argparse.ArgumentParser()
        parser.add_argument("--flag", required=True)
        parser.add_argument("--type", required=True, choices=['caesar', 'rot13', 'vigenere', 'xor'])
        args = parser.parse_args()
        flag, cipher_type = args.flag, args.type

    key = None
    encrypted = ""

    if cipher_type == 'caesar':
        key = random.randint(1, 25)
        encrypted = caesar_cipher(flag, key)
    elif cipher_type == 'rot13':
        key = 13
        encrypted = caesar_cipher(flag, 13)
    elif cipher_type == 'vigenere':
        key = ''.join(random.choice(string.ascii_lowercase) for _ in range(random.randint(5, 8)))
        encrypted = vigenere_cipher(flag, key)
    elif cipher_type == 'xor':
        key = random.randint(1, 255)
        raw_xor = xor_cipher(flag, key)
        encrypted = raw_xor.encode().hex()
        key = hex(key)

    # Вывод результата
    print("\n" + "—"*40)
    print(f"✅ ЧЕЛЛЕНДЖ ГОТОВ!")
    print(f"Тип: {cipher_type.upper()}")
    print(f"Зашифрованный текст: {encrypted}")
    if cipher_type != 'rot13':
        print(f"Ключ: {key}")
    
    # Генерируем команду для дешифратора
    key_arg = f"--key {key}" if cipher_type != 'rot13' else ""
    solve_cmd = f"python solve_challenge.py --text \"{encrypted}\" --type {cipher_type} {key_arg}"
    
    print("\n[!] КОМАНДА ДЛЯ ПРОВЕРКИ (СКОПИРУЙТЕ ЕЕ):")
    print(solve_cmd)
    print("—"*40 + "\n")

if __name__ == "__main__":
    main()