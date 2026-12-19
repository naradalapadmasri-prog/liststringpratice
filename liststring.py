def  vowels(str):
	str=str.upper()
	c=''
	vowel="AEIOU"
	for ch in str:
		if ch in vowel and ch not in c:
			c+=ch
	return c
	
str="Rama Rao"
print("distinct vowel:", vowels(str))
		



d = { x :  2 * x    for    x   in   range(5) }
print(d)# {0:0, 1:2, 2:4, 3:6, 4:8}

d = {x : x ** 3   for    x   in  range(5)}
print(d) #{0:0, 1:1,2:8, 3:27, 4:64
print(type(d))

Write  a  program  to  determine  frequency  of  each  alphabet  in  the  string   in  alphabetical  order
(ignoring  the  case)

Let  input  be   RamA raO
What  is  the  output ?  --->  {'A' : 3 , 'M' : 1 , 'O' : 1 , 'R' : 2}  in  alphabetical  order

def   frequency(str):
	str=str.upper()
	b=sorted(str)
	c={}
	count=0
	for ch in b:
		c[ch]=c.get(ch,0)+1
	return c
str="rama rao"
print(frequency(str))

def roman(n):
	str=""
	for i in n:
		str

a = [ (10 , 20 , 30) , (40 , 50 , 60) , (70 , 80 , 90)]
b = {}
#b.update(a)
print(b)
c = [(10,) , (20,) , (30,)]
b . update(c)
print(b)

a = [ ('R' , 'Red') , ('G' , 'Green') , ('B' , 'Blue')]
b = {'Y' : 'Yellow', 'G' : 'Gray'}
b . update(a)
print(b)
a . update(b)

a = {10 : 'Rama' , 20 : 'Sita' , 15 : 'Rajesh'}
x , y , z = a . keys()
print(x)
print(y)
print(z)
print()
x , y , z = a . values()
print(x)
print(y)
print(z)
print()
x , y ,  z = a . items()
print(x)
print(y)
print(z)
print()
(rno1 , sname1) , (rno2 , sname2) , (rno3 , sname3) = a . items()
print(rno1 , sname1)
print(rno2 , sname2)
print(rno3 , sname3)

a  =  {'Empno'  :  25 ,  'Ename'  :  'Rama  Rao'  ,  'Sal'  :  1000.65  }

x,y,z=a.values()
print(x)
print(y)
print(z)
x,y,z=a.keys()
print(x)
print(y)
print(z)

a  =  {'Empno'  :  25,  'Ename'  :  'Rama  Rao'  ,  'Sal'  :  1000.65  }
print(a)
print(id(a))
a.update({'Sal': 2000})
a.update({'Ename':'Sita'})
a.update({'Empno': 35})
print(a)
print(id(a))

a = { }
a.update({10:'rama'})
a.update({20:'sita'})
a.update({15:'kiran'})
print(a)

a =  {'Empno'  :  25,  'Ename'  :  'Rama  Rao'  ,  'Sal'  :  1000.65  }
print(a)
a.pop('Sal')
print(a)

a = input('Enter  dictionary  :  ')
print(a)
print(type(a))
b = eval(a)
print(b)
print(type(b))

Let  input  be   {10 : 'A' , 20 : 'B' , 15 : 'C' , 5 : 'D' , 12 : 'E'}
    What  is  the  output ?  ---> {5 : 'D' , 10 : 'A' ,  12 : 'E' ,  15 : 'C' , 20 : 'B'}

2) Both  input  and  output  are  dictionaries

3) Hint:  Use  sorted()  function

def  sort(a):
	b=sorted(a)
	c={}
	for ch in b:
		c.update({ch:a[ch]})
	return c
		
a={10 : 'A' , 20 : 'B' , 15 : 'C' , 5 : 'D' , 12 : 'E'}
print(sort(a))
