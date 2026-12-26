def get_reversed(num:list) -> int:
    reverse_list = list()
    for i in range(len(num) - 1, -1, -1):
        reverse_list.append(num[i])
    return reverse_list
    #left = 0
    #right = len(num) - 1

    #while left < right:
     #   num[left], num[right] = num[right], num[left]
      #  left += 1
       # right -= 1
    #return num

if __name__ == "__main__":
    try:
        input_list = list(input("enter a input list").split(","))
        formatted_list = list()
        for num in input_list:
            formatted_list.append(int(num))
        print(formatted_list)
        # reversed_order = get_reversed(input_list)
        #print(input_list)
        reverse_val = get_reversed(formatted_list)
        print(f"given list is reverse list {reverse_val}")
    except Exception as e:
        print(type(e).__name__)
        print(str(e))
