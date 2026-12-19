
def largest_value(a):
	largest=a[0]
	for i in a:
		if i>largest:
			largest=i
	return largest
	
a=[10,20,30,40]
print(largest_value(a))



def second_value(a):
	largest=a[0]
	secondla=a[0]
	for i in a:
		
		if i > largest:
			
			secondla=largest
			largest=i
			
		elif i>secondla and i!=largest:
			secondla=i
			
	return secondla
	
	
a=[10,20,30,40]
print(second_value(a))