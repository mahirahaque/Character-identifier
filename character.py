# This is a program that accepts a character and performs the following:
#a. print whether the character is a letter or numeric digit or a special character.
#b. if the character is a letter, print whether the letter is uppercase or lowercase
#c. if the character is a numeric digit, prints its name in text (e.g., if input is 9, output is nine)

#Making a function which converts the digit input into the name of the digit
def digit_to_word(d):
    words = ["zero", "one", "two", "three", "four", #Made a list of names
             "five", "six", "seven", "eight", "nine"]
    return words[int(d)] #converts the string input into the numeric data type and uses it as an index to access the digit names

# take input
ch = input("Enter a single character: ")

# a. check character type
if ch.isalpha():  # if it's a letter
    print(f"{ch} is a letter.")
    
    # b. check case
    if ch.isupper():
        print(f"{ch} is in uppercase.")
    else:
        print(f"{ch} is in lowercase.")

elif ch.isdigit():  # if it's a digit
    print(f"{ch} is a numeric digit.")
    
    # c. print its name
    print(f"Digit name: {digit_to_word(ch)}")

else:  # special character
    print(f"{ch} is a special character.")
