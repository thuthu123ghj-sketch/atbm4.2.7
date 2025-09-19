def caesar_shift(text, k):
    result = []
    for ch in text:
        if 'A' <= ch <= 'Z':  # chữ hoa
            base = ord('A')
            idx = ord(ch) - base
            new_idx = (idx + k) % 26
            result.append(chr(new_idx + base))
        elif 'a' <= ch <= 'z':  # chữ thường
            base = ord('a')
            idx = ord(ch) - base
            new_idx = (idx + k) % 26
            result.append(chr(new_idx + base))
        else:  # giữ nguyên ký tự khác
            result.append(ch)
    return ''.join(result)

# Dữ liệu
plaintext = "AnhThu"
k = 7

ciphertext = caesar_shift(plaintext, k)
print("Plaintext:", plaintext)
print("Ciphertext:", ciphertext)