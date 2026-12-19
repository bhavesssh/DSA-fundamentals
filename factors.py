def count_factors(nums: int) -> int:
    if nums < 1:
        raise ValueError("Number must be a positive integer")
    factors = 1
    count = 0
    while factors * factors <= nums:
        if nums % factors == 0:
            count += 1
        if factors != nums // factors:
            count += 1
        factors += 1 
    return count
if __name__ == "__main__":
    input_number = int(input("Enter a number: "))
    total_factors = count_factors(input_number)
    print(total_factors)