num=1634

num_copy=num

input_num=num

digit_count=0

while(num!=0):
    digit=num%10

    digit_count+=1

    num=num//10

armstrong=0

while(num_copy!=0):

    n=num_copy%10

    armstrong+=n**digit_count

    num_copy=num_copy//10

if num==armstrong:

    print("armstrong number")

else:
    print("is not an armstrong number")