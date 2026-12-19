#Count of odd numbers in list if it is an empty list return [] 
'''
def odd(a):
	sum=0
	for i in a:
		if i%2!=0:
			sum+=i
	return sum
	
a=eval(input("enter list:"))
print(odd(a))

a=eval(input("enter list:"))
count=len([i for i in a if i%2!=0])
print(count)


def add(a):
	count=0
	for i in range(len(a)):
		print(i, a[i])
		count+=1
	return count
a=eval(input("enter list:"))
print("count", add(a))


def even(a):
	sum=0
	for i in a:
		if i%2==0:
			sum=sum+i
	return sum
	
a=eval(input("enter list:"))
print(even(a))


def lar(a):
	max=a[0]
	for i in range(len(a)):
		if i>max:
			max=i
	return max
a=eval(input("enter list:"))
print(lar(a))

'''
daf lar(a):
	min=a[0]
	for i in a:
		if min<i:
			min=i
	return min
a=eval(input("enter list:"))
print(add(a))
