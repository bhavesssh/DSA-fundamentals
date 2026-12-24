def  marge_into_sorted_list(list1:list,list2:list)->list:
    list1_index = 0
    list2_index = 0
    
    list1=sorted(list1)
    list2=sorted(list2)
    
    marge_list = []
    
    while list1_index<len(list1) and list2_index<len(list2):
        
        if list1[list1_index]<list2[list2_index]:
            marge_list.append(list1[list1_index])
            list1_index+=1
        else:
           marge_list.append(list2[list2_index])
           list2_index+=1
    
    while list2_index<len(list2):
            marge_list.append(list2[list2_index])
            list2_index+=1

    return marge_list

if __name__ == "__main__":
    try:
      input_lisr1 =  list(input("Enter a fiest list").split(","))
      input_lisr2 =  list(input("Enter a fiest list").split(","))
      
      formatted_list1 = []
      formatted_list2 = []
      
      for num in input_lisr1:
         formatted_list1.append(int(num))
      print(f"list 1: {formatted_list1}")
      
      for num in input_lisr2:
         formatted_list2.append(int(num))
      print(f"list 2: {formatted_list2}")
      
      marge_sorted_list = marge_into_sorted_list(formatted_list1,formatted_list2)
      print(f"marge list :{marge_sorted_list}")
    
    except Exception as e:
        print(type(e).__name__)
        print(str(e))