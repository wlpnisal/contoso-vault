def count_letters(text: str)-> str:
  count: int = 0
  for char in text:
    if "A"<=char<="Z":
      count+=1
    if "a"<=char<="z":
      count+=1
    
  return count


message: str=input("Message: ")
letter_count : int = count_letters(message)
print("Letters:",letter_count) 
  