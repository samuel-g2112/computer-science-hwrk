import base64

def base64_encode(message):
    encoded = base64.b64encode(message.encode())
    return encoded.decode()

def base64_decode(message):
    decoded = base64.b64decode(message)
    return decoded.decode()

def morse_encode(message):
    char_to_dots = {
        'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.', 'F': '..-.',
        'G': '--.', 'H': '....', 'I': '..', 'J': '.---', 'K': '-.-', 'L': '.-..',
        'M': '--', 'N': '-.', 'O': '---', 'P': '.--.', 'Q': '--.-', 'R': '.-.',
        'S': '...', 'T': '-', 'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-',
        'Y': '-.--', 'Z': '--..', ' ': ' ', '0': '-----',
        '1': '.----', '2': '..---', '3': '...--', '4': '....-', '5': '.....',
        '6': '-....', '7': '--...', '8': '---..', '9': '----.',
        '&': '.-...', "'": '.----.', '@': '.--.-.', ')': '-.--.-', '(': '-.--.',
        ':': '---...', ',': '--..--', '=': '-...-', '!': '-.-.--', '.': '.-.-.-',
        '-': '-....-', '+': '.-.-.', '"': '.-..-.', '?': '..--..', '/': '-..-.'
    }

    encoded = ""

    for i in message:
        encoded += char_to_dots.get(i, "?") + " " #"?" is for error

    return encoded

def morse_decode(message):
    dots_to_char = {
    '.-': 'A', '-...': 'B', '-.-.': 'C', '-..': 'D', '.': 'E',
    '..-.': 'F', '--.': 'G', '....': 'H', '..': 'I', '.---': 'J',
    '-.-': 'K', '.-..': 'L', '--': 'M', '-.': 'N', '---': 'O',
    '.--.': 'P', '--.-': 'Q', '.-.': 'R', '...': 'S', '-': 'T',
    '..-': 'U', '...-': 'V', '.--': 'W', '-..-': 'X', '-.--': 'Y',
    '--..': 'Z',
    '-----': '0', '.----': '1', '..---': '2', '...--': '3',
    '....-': '4', '.....': '5', '-....': '6', '--...': '7',
    '---..': '8', '----.': '9',
    '.-...': '&', '.----.': "'", '.--.-.': '@', '-.--.-': ')',
    '-.--.': '(', '---...': ':', '--..--': ',', '-...-': '=',
    '-.-.--': '!', '.-.-.-': '.', '-....-': '-', '.-.-.': '+',
    '.-..-.': '"', '..--..': '?', '-..-.': '/'
    }

    decoded = ""

    for i in message.split(): #split letters
        decoded += dots_to_char.get(i, "?")

    return decoded

def caesar_encode(message, step):
    alphabet = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]

    encoded = ""

    for i in message.upper():
        if i in alphabet:
            new_index = (alphabet.index(i) + step) % 26
            encoded += alphabet[new_index]
        else:
            encoded += i

    return encoded

def caesar_decode(message, step):
    return caesar_encode(message, -1*step)

message = input("Enter a message: ").upper()

print(morse_encode(message))
print(caesar_encode(message, 6))
