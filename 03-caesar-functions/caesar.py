ALPHABET_SIZE: int = 26
message: str = input("Message: ")
key: int = int(input("Key: "))


def shift_char(character: str, key: int) -> str:
  if not character.isalpha():
    return character
  elif character.isupper(): 
   position: int = ord(character) - ord("A")
   shifted_position: int = (position + key) % ALPHABET_SIZE
   shifted_character: str = chr(ord("A") + shifted_position)
  else:
   position: int = ord(character) - ord("a")
   shifted_position: int = (position + key) % ALPHABET_SIZE
   shifted_character: str = chr(ord("a") + shifted_position)

  return shifted_character

def encrypt(message: str, key: int) -> str:
  ciphertext: str = ""
  for character in message:
    ciphertext += shift_char(character, key)

  return ciphertext

def decrypt(ciphertext: str,key: int) -> str:
  
    plaintext: str = encrypt(ciphertext,-key)

    return plaintext


encrypt_msg: str= encrypt(message,key)
decrypt_msg: str= decrypt(encrypt_msg,key)


print("Ciphertext:",encrypt_msg)
print("Plaintext:",decrypt_msg)


assert decrypt_msg==message

