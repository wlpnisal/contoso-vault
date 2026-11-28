ALPHABET_SIZE: int = 26

message: str = input("Message: ")
key: int = int(input("Key: "))
ciphertext: str = ""
plaintext: str = ""

for letter in message:
    shifted: int = ord(letter)+key
    if "A"<= letter <="Z":
      if shifted>ord("Z"):
       shifted -= ALPHABET_SIZE
      ciphertext += chr(shifted)
    elif "a"<= letter <="z": 
      if shifted>ord("z"):
        shifted -= ALPHABET_SIZE
      ciphertext += chr(shifted)
    else:
      ciphertext += letter
    
print("Ciphertext: ",ciphertext)


for letter in ciphertext:
    shifted: int = ord(letter)-key
    if "A"<= letter <="Z": 
      if shifted<ord("A"):
       shifted += ALPHABET_SIZE
      plaintext += chr(shifted)
    elif "a"<= letter <="z":
      if shifted<ord("a"):
        shifted += ALPHABET_SIZE
      plaintext += chr(shifted)
    else:
      plaintext += letter
    
print("Plaintext: ",plaintext)
    
assert plaintext==message





#Another method that I did, I just 


# ALPHABET_SIZE: int = 26

# message: str = input("Message: ")
# key: int = int(input("Key: "))
# ciphertext: str = ""
# plaintext: str = ""

# for letter in message:
#     if "A"<= letter <="Z":
#       shifted: int = ord(letter)+key
#       if shifted>ord("Z"):
#        shifted -= ALPHABET_SIZE
#       ciphertext += chr(shifted)
#     elif "a"<= letter <="z":
#       shifted: int = ord(letter)+key
#       if shifted>ord("z"):
#         shifted -= ALPHABET_SIZE
#       ciphertext += chr(shifted)
#     else:
#       ciphertext += letter
    
# print("Ciphertext: ",ciphertext)


# for letter in ciphertext:
#     if "A"<= letter <="Z":
#       shifted: int = ord(letter)-key
#       if shifted<ord("A"):
#        shifted += ALPHABET_SIZE
#       plaintext += chr(shifted)
#     elif "a"<= letter <="z":
#       shifted: int = ord(letter)-key
#       if shifted<ord("a"):
#         shifted += ALPHABET_SIZE
#       plaintext += chr(shifted)
#     else:
#       plaintext += letter
    
# print("Plaintext: ",plaintext)
    
# assert plaintext==message













