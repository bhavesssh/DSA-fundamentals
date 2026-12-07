def odd_all_number(nums:list[int])->int:
  find_ans:int = 0
  odd_num:list[int]=[]
  for index in nums:
      if index % 2 != 0:
        odd_num.append(index)
        print(f"odd number:{odd_num}")
        find_ans += index
  return find_ans
      
if __name__ == "__main__":
    try:
        nums:list[int] = list(map(int, input("enter a  numbers :").split(",")))
        find_ans = odd_all_number(nums)
        print(f"sum of odd number:{find_ans}")
    except ValueError as e:
        print(type(e).__name__)
        print(str(e))