class TranspositionCipher:
    def __init__(self):
        pass

    def encrypt(self, text, key):
        encrypted_text = ''
        for col in range(key):
            pointer = col
            while pointer < len(text):
                encrypted_text += text[pointer]
                pointer += key
        return encrypted_text

    def decrypt(self, text, key):
        base = len(text) // key
        extra = len(text) % key
        columns = []
        start = 0
        for col in range(key):
            length = base + (1 if col < extra else 0)
            columns.append(text[start:start + length])
            start += length
        decrypted_text = ''
        for row in range(base + (1 if extra else 0)):
            for col in range(key):
                if row < len(columns[col]):
                    decrypted_text += columns[col][row]
        return decrypted_text
