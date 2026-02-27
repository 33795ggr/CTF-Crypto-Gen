import argparse

def caesar_cipher(text, shift, encrypt=False):
    shift = -shift if not encrypt else shift
    res = ""
    for c in text:
        if c.isalpha():
            s = ord('a') if c.islower() else ord('A')
            res += chr((ord(c) - s + shift) % 26 + s)
        else: res += c
    return res

def vigenere_cipher(text, key, encrypt=False):
    res, key = "", key.lower()
    idx = 0
    for c in text:
        if c.isalpha():
            s = ord('a') if c.islower() else ord('A')
            shift = ord(key[idx % len(key)]) - ord('a')
            if not encrypt: shift = -shift
            res += chr((ord(c) - s + shift) % 26 + s)
            idx += 1
        else: res += c
    return res

def xor_cipher(text, key):
    return "".join(chr(ord(c) ^ key) if c.isalpha() else c for c in text)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--text", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--key", default="")
    args = parser.parse_args()

    if args.type == 'caesar':
        print(f"\n🔓 Флаг: {caesar_cipher(args.text, int(args.key))}")
    elif args.type == 'rot13':
        print(f"\n🔓 Флаг: {caesar_cipher(args.text, 13)}")
    elif args.type == 'vigenere':
        print(f"\n🔓 Флаг: {vigenere_cipher(args.text, args.key)}")
    elif args.type == 'xor':
        key_val = int(args.key, 16) if args.key.startswith('0x') else int(args.key)
        raw_text = bytes.fromhex(args.text).decode()
        print(f"\n🔓 Флаг: {xor_cipher(raw_text, key_val)}")

if __name__ == "__main__":
    main()