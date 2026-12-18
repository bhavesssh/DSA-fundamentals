def count_factors(nums: int) -> int:
    if nums < 1:
        raise ValueError("Number must be a positive integer")
    factors = 1
    count = 0
    while factors * factors <= nums:
        if nums % factors == 0:
            count += 1
        print(factors)
        if factors != nums // factors:
            count += 1
        print(nums // factors)
        factors += 1 
    return count

def find_factors(nums: int) -> list[int]:
    if nums < 1:
        raise ValueError("Number must be a positive integer")
    factors = 1
    factors_list:list = []
    while factors * factors <= nums:
        if nums % factors == 0:
            factors_list.append(factors)
            if factors != nums // factors:
                factors_list.append(nums // factors)
        factors += 1
    return sorted(factors_list)

def find_prime(num: int) -> bool:
    if num < 1:
        raise ValueError("Number must be a positive integer")
    factors = 1
    count = 0
    while factors * factors < num:
        if num % factors == 0:
            count += 1
        if factors != num // factors:
            count += 1
        factors += 1
    if count == 0:
        return True
    else:
        return False

if __name__ == "__main__":
    try:
        input_number = int(input("Enter a divisor: "))
        total_factors = count_factors(input_number)
        factors_list = find_factors(input_number)
        sum_of_factors = sum(factors_list)
        print(sum_of_factors)
        is_prime = find_prime(input_number)
        print(f"check if {input_number} is prime:{is_prime}")
        print(f"{input_number} is a prime number")
        print(f"Total factors of {input_number} has: {total_factors} factors")
        print(f"{input_number}has these list of factors:{factors_list}")
        print(f"sum of all factors of this number is{input_number}:{sum_of_factors}")
    except Exception as error:
        print(type(error).__name__)
        print(str(error))