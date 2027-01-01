def reversed_char(input_string: str) -> str:

    reversed_text = ""

    for char in input_string:
        reversed_text = char + reversed_text

    return reversed_text


if __name__ == "__main__":
    try:
        input_string = input("Enter a name: ")
        reversed_str = reversed_char(input_string)
        print(reversed_str)

    except Exception as e:
        print(type(e).__name__)
        print(str(e))