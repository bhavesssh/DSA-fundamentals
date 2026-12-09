def get_reversed_num(input_num:int)->int:
    
    reversed_num = 0
    while input_num > 0:
        remainder = input_num % 10
        reversed_num = reversed_num * 10 + remainder
        input_num = input_num // 10
    return reversed_num
if __name__ =="__main__":
    try:
        input_num = int(input("Enter a number:"))
        reversed_num = get_reversed_num(input_num)
        print(f"The reversed number is: {reversed_num}")
    except Exception as error:
        print(type(error).__name__)
        print(str(error))