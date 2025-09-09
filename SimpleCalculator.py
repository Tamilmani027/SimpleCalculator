def addition(a,b):
	return a+b
def subtraction(a,b):
	return a-b
def multiplication(a,b):
	return a*b
def division(a,b):
	return a/b

while True:
	a=int(input("Enter first number:"))
	b=int(input("Enter second number:"))
	operation=input("Enter operation to perform(+,-,*,/):")
	if operation=='+':
		print(addition(a,b))
	elif operation=='-':
		print(subtraction(a,b))
	elif operation=='*':
		print(multiplication(a,b))
	elif operation=='/':
		try:
			print(division(a,b))
		except:
			print(ZeroDivisionError)
	else:
		print("invalid operation:")
