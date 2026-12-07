def sum_all_number(nums:list[int])->int:
  find_ans:int = 0
  even_num:list[int]=[]
  for index in nums:
      if index % 2 == 0:
        even_num.append(index)
        print(f"even number:{even_num}")
        find_ans += index
  return find_ans
      
if __name__ == "__main__":
    try:
        nums:list[int] = list(map(int, input("enter a  numbers :").split(",")))
        find_ans = sum_all_number(nums)
        print(f"sum of even number:{find_ans}")
    except ValueError as e:
        print(type(e).__name__)
        print(str(e))