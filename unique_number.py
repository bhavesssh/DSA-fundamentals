def get_unique_list(nums:list)->list:
    unique_list:list = list()
    for num in nums:
        if num not in unique_list:
            unique_list.append(num)
    return unique_list

if __name__ == "__main__":
    try:
        input_list = list(input("enter your list").split(","))
        print(f"input_list{input_list}")
        formatted_list =[]
        for nums in input_list:
            formatted_list.append(int(nums))
        print(f"formatted_list{formatted_list}")
        unique_list = get_unique_list(formatted_list)
        print(unique_list)
    except Exception as e:
      print(type(e).__name__)
      print(str(e))