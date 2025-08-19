# integer---int

num1=10
print(num1) #10
print(type(num1)) #<class 'int'>

# float 

num2=10.5
print(num2) # 10.5
print(type(num2)) #<class 'float'>

# boolean --> bool
is_pass = True
print(is_pass) #True
print(type(is_pass)) #<class 'bool'>

# String1 --> str "" ---> single line string.
course = "BCA Full Stack Python Programming" 
print(course) #BCA Full Stack
print(type(course)) #<class 'str'>

# String2 --> str '' ---> single line string
college = 'JECRC University'
print(college)
print(type(college))

# String2 --> str ''' ''' ---> mutli line string

message='''This is Line1 
        This is Line2 
This is Line3'''
print(message)
print(type(message))


# String2 --> str """ """  ---> mutiline string

message="""This is Line1 
        This is Line2 
This is Line3"""
print(message)
print(type(message))

# Complex data type ==> a+bj ==> 10+20j

n1 = 10+20j
print(n1) #(10+20j)
print(type(n1)) #<class 'complex'>
print("Real: ",n1.real) # 10.0
print('Imag: ',n1.imag) #20.0

# List Data type
#     -7 -6 -5 -4     -3     -2    -1    
todo=[10,20,30,True, False, 10.5,10+3j]
#     0  1  2    3     4      5    6
print(todo)
print(type(todo))

print(todo[3]) # True
print(todo[0]) #10
print(todo[0:3]) # [10, 20, 30]
print(todo[3:5]) # [True, False]
print(todo[6]) #(10+3j)
print(todo[-1]) #(10+3j)
print(todo[-3]) #False




