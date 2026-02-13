
for i in range(1,5):
 print(i)

sum=0
for i in range(1,5):
  sum+=i
print(sum)

print("Odd Numbers")
for i in range(1,6):
  if i%2!=0:
    print(i)
  
print("Even Numbers")
for i in range(1,6):
    if i%2==0:
      print(i)
sum2=0
for i in range(1,6):
  if i%2!=0:
    sum2=sum2+i
  
print("Sum of odd numbers",sum2)

sum3=0
for i in range(1,6):
   if(i%2==0):
      sum3=sum3+i 

print("Sum of even numbers",sum3)

