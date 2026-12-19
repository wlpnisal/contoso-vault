def count_letters(text: str)-> int:
  count: int = 0
  for char in text:
    if char.isalpha():
      count += 1

  return count


message: str=input("Message: ")
letter_count : int = count_letters(message)
print("Letters:",letter_count) 
  