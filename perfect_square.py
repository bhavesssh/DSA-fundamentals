def is_perfect_square(number: int) -> bool:
    if number < 0:
        return False

    if number == 0 or number == 1:
        return True

    half = number // 2

    for num in range(half + 1):
        if num * num == number:
            print(num)
            print(num * num)
            return True

    return False


if __name__ == "__main__":
    try:
        input_number = int(input("Enter a number: "))
        print(f"Is perfect square: {is_perfect_square(input_number)}")
    except Exception as error:
        print(type(error).__name__)
        print(str(error))