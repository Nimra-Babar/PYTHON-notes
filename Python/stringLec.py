
# Example of a multi-line string
multi_line_string = """This is a
multi-line string"""
print(f"Multi-line String: {multi_line_string}, Type: {type(multi_line_string)}")

# Using isdigit() method
numeric_string = "12345"
print("Is Digit: ", numeric_string.isdigit())

# Using isalpha() method
alpha_string = "Hello"
print("Is Alpha: ", alpha_string.isalpha())

# Using isalnum() method
alphanumeric_string = "Hello123"
print("Is Alphanumeric: ", alphanumeric_string.isalnum())

# Using isspace() method
space_string = "   "
print("Is Space: ", space_string.isspace())

# Using capitalize() method
uncapitalized_string = "hello world"
print("Capitalized: ", uncapitalized_string.capitalize())

# Using title() method
sentence_string = "hello world from python"
print("Title Case: ", sentence_string.title())

# Using swapcase() method    #convert capital to small and small to capital
mixed_case_string = "Hello World"
print("Swap Case: ", mixed_case_string.swapcase())

# Using format() method with keyword arguments
formatted_string = "My name is {name}, I am {age} years old".format(name="Alice", age=30)
print("Formatted with keywords: ", formatted_string)

# String methods and types with examples
string_example = "Hello, World!"
print(f"String: {string_example}, Type: {type(string_example)}")

# string methods
print("Length of the string: ", len(string_example))  # Returns the number of characters in the string
print("Upper case: ", string_example.upper())  # Converts all characters to uppercase
print("Lower case: ", string_example.lower())  # Converts all characters to lowercase
print("Strip: ", string_example.strip())  # Removes leading and trailing whitespace
print("Split: ", string_example.split('l'))  # Splits the string at each comma into a list
print("Replace: ", string_example.replace('Hello', 'Hi'))  # Replaces 'Hello' with 'Hi' in the string
print("Join: ", ', '.join(string_example.split(',')))  # Joins elements of the list into a string with ', ' separator
print("Find: ", string_example.find('mama'))  # Returns the index of the first occurrence of 'World'
print("Index: ", string_example.index('World'))  # Similar to find, but raises an exception if not found
print("Count: ", string_example.count('o'))  # Counts the number of occurrences of 'o'
print("Starts with: ", string_example.startswith('Hello'))  # Checks if the string starts with 'Hello'
print("Ends with: ", string_example.endswith('World'))  # Checks if the string ends with 'World'
print("Formatting: ", "My name is {}, I am {} years old".format("John", 21))  # Formats the string with specified values