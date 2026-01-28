#24 game solver

# Ask for inputs
num1 = float(input("Number 1: "))
num2 = float(input("Number 2: "))
num3 = float(input("Number 3: "))
num4 = float(input("Number 4: "))

#Make a list of all combinations of the 4 input numbers, each combination is a 4 number string separated by commas: ["1,2,3,4", "4,3,2,1", ...]
combinations_list=[]
list_of_four=[num1,num2,num3,num4]
for x in list_of_four:
    list_of_three=[num1,num2,num3,num4]
    list_of_three.remove(x)
    for y in list_of_three:
        list_of_two=list_of_three
        list_of_two.remove(y)
        for z in list_of_two:
            list_of_one=list_of_two
            list_of_one.remove(z)
            last_num =list_of_one[0] 
            combinations_list.append(str(x)+","+str(y)+","+str(z)+","+str(last_num))

#Define each operation as individual function to be tested later in random combinations
def add(x,y):
    return x + y
def subtract(x,y):
    return x - y
def multiply(x,y):
    return x * y
def divide(x,y):
    if y!=0:
        return x / y
    else:
        return -99999999999
op_list = [add,subtract,multiply,divide]

#Make a dictionary to assign each operation to its display symbol for final results display
op_display = {
    add:" + ",
    subtract:" - ",
    multiply:" * ",
    divide:" / ",
    }


#Test each combination of numbers with each combination of operations for a solution
solution_status=0
for x in combinations_list:
    if solution_status==1:
                break
    combination_string = str(x)
    firsr_num = float(combination_string[0: combination_string.find(',')])
    middle_two_numbers = combination_string[(combination_string.find(',')+1):(combination_string.rfind(','))]
    second_num= float(middle_two_numbers[0:middle_two_numbers.find(',')])
    third_num = float(middle_two_numbers[middle_two_numbers.find(',')+1:len(middle_two_numbers)])
    fourth_num = float(combination_string[combination_string.rfind(',')+1:len(combination_string)])
    
    for a in op_list:
        if solution_status==1:
                break
        for b in op_list:
            if solution_status==1:
                break
            for c in op_list:

                if c(b(firsr_num, second_num),a(third_num,fourth_num)) == 24:
                    print("( "+str(firsr_num)+op_display[b]+str(second_num)+" )"+op_display[c]+"( "+str(third_num)+op_display[a]+str(fourth_num)+" )")
                    solution_status = 1
                    break

                if c(a(firsr_num, second_num),b(third_num,fourth_num)) == 24:
                    print("( "+str(firsr_num)+op_display[a]+str(second_num)+" )"+op_display[c]+"( "+str(third_num)+op_display[b]+str(fourth_num)+" )")
                    solution_status = 1
                    break

                if a(b(firsr_num, second_num),c(third_num,fourth_num)) == 24:
                    print("( "+str(firsr_num)+op_display[b]+str(second_num)+" )"+op_display[a]+"( "+str(third_num)+op_display[c]+str(fourth_num)+" )")
                    solution_status = 1
                    break

                if a(c(firsr_num, second_num),b(third_num,fourth_num)) == 24:
                    print("( "+str(firsr_num)+op_display[c]+str(second_num)+" )"+op_display[a]+"( "+str(third_num)+op_display[b]+str(fourth_num)+" )")
                    solution_status = 1
                    break

                if b(a(firsr_num, second_num),c(third_num,fourth_num)) == 24:
                    print("( "+str(firsr_num)+op_display[a]+str(second_num)+" )"+op_display[b]+"( "+str(third_num)+op_display[c]+str(fourth_num)+" )")
                    solution_status = 1
                    break

                if b(c(firsr_num, second_num),a(third_num,fourth_num)) == 24:
                    print("( "+str(firsr_num)+op_display[c]+str(second_num)+" )"+op_display[b]+"( "+str(third_num)+op_display[a]+str(fourth_num)+" )")
                    solution_status = 1
                    break
                
if solution_status!=1:
    print ("There are No Solutions")

    
