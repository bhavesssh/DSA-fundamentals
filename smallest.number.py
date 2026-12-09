def find_samllest_number(nums:list[int])->int:
  find_ans:int = nums[0]
  
  for index in nums:
      if index < find_ans:
        find_ans = index
  return find_ans

if __name__ == "__main__":
    try:
        nums:list[int] = list(map(int, input("enter a  numbers :").split(",")))
        find_ans = find_samllest_number(nums)
        print(find_ans)
    except ValueError as e:
        print(type(e).__name__)
        print(str(e))