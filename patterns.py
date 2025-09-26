for i in range(5):
    for i in range(5):
        print("*",end="...")
    print()

count=1
for i in range(3):
    for j in range(3):
        if count%2==0:
            print("*",end="   ")
            count+=1
        else:
            print(count,end="   ")
            count+=1
    print()




list1=[0,1,1,2,3,5,8,13,21,34]
count=0
p1=0
switch=0
while True:
    if count<3:
        False
    if p1==0:
        print(list1[p1])
    else:
        switch=p1
        print(list1[p1])
        for i in range(p1):
            print(list1[switch+1]+list1[switch+2])
            switch+=2
            count+=1
            p1+=1




list1=[0,1,1,2,3,5,8,13,21,34]
count=0
p1=0
switch=0
while True:
    if count>4:
        break
    if p1==0:
        print(list1[p1])
        p1+=1
        count+=1
    else:
        switch=p1
        print(list1[p1],end=",")
        for i in range(p1):
            print(list1[switch+1]+list1[switch+2],end=",")
            switch+=2
            count+=1
        p1+=1
        print()


num=int(input("enter anumber:"))
left_top=1
left_down=2
right_up=num-1
right_down=num
for i in range(num+1):
    for j in range(num):
        if i==0:
            print(left_top,end="  ")
            left_top+=1
        elif j==0:
            if j==0 and i==num-1:
                continue
            else:
                print(left_down,end="")
                left_down+=1
        else:
            if j==num-1 and not i==num-1:
                print(right_up,end="")
                right_up-=1
            elif i==num-1:
                print(right_down,end="  ")
                right_down-=1
            else:
                print("    ",end=" ")
    print()


num = int(input("Enter a number: "))

for i in range(num):
    for j in range(num):
        if i == 0:  # top row
            print(j+1, end="  ")
        elif i == num-1:  # bottom row
            print(num-j, end="  ")
        elif j == 0:  # left column
            print(i+1, end="  ")
        elif j == num-1:  # right column
            print(num-i, end="  ")
        else:  # hollow space
            print(" ", end="  ")
    print()

    
    
        
        
            
        
            
            
            
        





        
    
