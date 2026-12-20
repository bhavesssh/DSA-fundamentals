def find_digital_root(number: int) -> int:
    if number < 0:
        raise ValueError("Number must be a non-negative integer")
    
    if number>= 0 and number <= 9:
        return number
    
    while number >=10:
        total = 0
        rem_num = number
        while rem_num > 0:
            total = total + rem_num % 10
            rem_num = rem_num // 10
        if total < 10 and total >=0:
            return total
        number = total
    return number
if __name__ == "__main__":
    try:
        input =int(input("Enter a number: "))
        digital_root = find_digital_root(input)
        print(f"digital root of the number {input} is:{digital_root}")
    except Exception as error:
        print(type(error).__name__)
        print(str(error))
    