ALPHABET_SIZE: int = 26
message: str = input("Message: ")
key: int = int(input("Key: "))


def shift_char(character: str, key: int) -> str:
 if "A" <= character <= "Z":
    shifted: int = ord(character) + key
    if shifted > ord("Z"):
      shifted -= ALPHABET_SIZE
      shift_character: str = chr(shifted)
    elif shifted < ord("A"):
      shifted += ALPHABET_SIZE
      shift_character: str = chr(shifted)
    else:
      shift_character: str = chr(shifted)
 elif "a" <= character <= "z":
    shifted: int = ord(character) + key
    if shifted > ord("z"):
      shifted -= ALPHABET_SIZE
      shift_character: str = chr(shifted)
    elif shifted < ord("a"):
      shifted += ALPHABET_SIZE
      shift_character: str = chr(shifted)
    else:
      shift_character: str = chr(shifted)
 else:
   shift_character = character

 return shift_character


def encrypt(message: str,key: int) -> str:
  ciphertext: str = ""
  for letter in message:
    ciphertext += shift_char(letter,key)

  return ciphertext  


def decrypt(ciphertext: str,key: int) -> str:
  
    plaintext: str = encrypt(ciphertext,-key)

    return plaintext


encrypt_msg: str= encrypt(message,key)
decrypt_msg: str= decrypt(encrypt_msg,key)


print("Ciphertext:",encrypt_msg)
print("Plaintext:",decrypt_msg)
    
assert decrypt_msg==message

