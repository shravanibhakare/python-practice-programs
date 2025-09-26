"""
class TY:
	user_name = 'shravu'
	def fun(self):
		return 'welcome ' + self.user_name
ty_obj = TY()
print(ty_obj.fun())
def count_characters_in_file(TXT):
    try:
        # Open the file in read mode
        with open(TXT, 'r', encoding='utf-8') as file:
            content = file.read()
        
        # Create a dictionary to count character frequencies
        char_frequency = {}
        for char in content:
            char_frequency[char] = char_frequency.get(char, 0) + 1
        
        return char_frequency
    
    except FileNotFoundError:
        return "Error: The file does not exist."
    except PermissionError:
        return "Error: Permission denied when trying to read the file."
    except Exception as e:
        return f"An unexpected error occurred: {str(e)}"

# Example usage
file_path = 'example.txt'
result = count_characters_in_file(file_path)
print(result)
"""
a = {'name' : 'John', 'age' : 20}
b = {'name' : 'May', 'age' : 23}
customers = {'c1' : a, 'c2' : b}
for x, obj in customers.items():
  print(x)
    
  for y in obj:
    print(y + ':', obj[y])
