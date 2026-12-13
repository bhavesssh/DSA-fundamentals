def check_palindrome(input_string:str)->bool:
    reverse_str = str()
    
    for char in input_string:
      reverse_str = char + reverse_str
    return input_string == reverse_str


if __name__ == "__main__":
    try:
        input_string = str (input("enter a string:").strip()).lower()
        is_palindrome = check_palindrome(input_string)
        print(f"is the string{input_string}is palindrome:{is_palindrome}")
    except Exception as error:
        print(type(error).__name__)
        print(str(error))