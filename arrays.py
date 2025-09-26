'''n=[16,17,4,3,5,2,1,2]
result=[]
l=n[0]
for i in n:
    if i>l:
        result.append(i)
        l=i
    else:
        l=i
if i!=n[-1]:
    result.append(i)
print(result)'''

#Write a program to remove duplicates from a sorted array.
'''list1=[1,2,3,3,4,5,5,6,6,7,7,7,8,9]
i=0
while i!=(len(list1)-1):
    if list1[i]==list1[i+1]:
        list1.remove(list1[i+1])
    else:
        i+=1
print(list1)'''


#Write a program to rotate an array by k positions.
list1=[1,2,3,4,5,6,7,8,9]
k=3
list1[:]=list1[k:]+list1[:k]
print(list1)


#Write a program to check if an array is a palindrome.




























    
        
    
        
    
        
    
    
