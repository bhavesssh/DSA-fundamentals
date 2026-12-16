def find_pair_sum(input_list:list, target_sum:int) -> list [list]:
    start = 0
    end = len(input_list) - 1
    pair_sum_list = []
    while start < end:
        if input_list[start] + input_list[end] == target_sum:
            pair_list:list = list()
            pair_list.append(input_list[start])
            pair_list.append(input_list[end])
            print(f"pair is:{pair_list}")
            pair_sum_list.append(pair_list)
        start += 1
        end -= 1
    return pair_sum_list

if __name__ == "__main__":
    try:
        input_list = list(input("Enter your list:").split(","))
        tarnsoform_input_list = []
        for index in input_list:
            tarnsoform_input_list.append(int(index))
        print(f"transformed input list is:{tarnsoform_input_list}")
        target_sum = int(input("Enter the target sum:"))
        pair_sum_list = find_pair_sum(tarnsoform_input_list, target_sum)
        print(f"pair sum list is:{pair_sum_list}")
    except Exception as error:
        print(type(error).__name__)
        print(str(error))