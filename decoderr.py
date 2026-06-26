def decode_caesar_cipher(encoded_message, shift_key):
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    decoded_message = ""

    for char in encoded_message:
        if char in alphabet:
            current_position = alphabet.find(char)
            new_position = (current_position - shift_key) % len(alphabet)
            decoded_message += alphabet[new_position]
        else:
            decoded_message += char  # Keep non-alphabetic characters as they are
    return decoded_message

# Get input from the user
encoded_msg = input("Enter the encoded message: ")
key = int(input("Enter the shift key: "))

# Decode the message
decoded_msg = decode_caesar_cipher(encoded_msg, key)
print("Decoded message:", decoded_msg)
