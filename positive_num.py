def get_positive_number(input_list:int)->list[int]:
    positive_list = []
    for index in input_list:
        if index > 0:
            positive_list.append(index)
    return positive_list
if __name__ == "__main__":
    try:
        input_list = list(input("enter your list:").split(","))
        print(f"input list is:{input_list}")
        tranform_input_list = []
        for index in input_list:
          tranform_input_list.append(int(index))
        print(f"transformed input list is:{tranform_input_list}")
        positive_num_list = get_positive_number(tranform_input_list)
        print(f"positive number list is:{positive_num_list}")
    except Exception as error:
        print(type(error).__name__)
        print(str(error))