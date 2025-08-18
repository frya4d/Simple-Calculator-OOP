class Cal:

	def __init__(self,num1,num2):
		self.num1=num1
		self.num2=num2

	def add(self):
		return self.num1 + self.num2

	def sub(self):
		return self.num1 - self.num2

	def mul(self):
		return self.num1 * self.num2

	def div(self):
		return self.num1 / self.num2


class Sen_Cal(Cal):
	def __init__(self,num1,num2):
		self.num1 = num1
		self.num2 = num2

	def mod(self):
		return self.num1 % self.num2


a = int(input("Enter First Number: "))
b = int(input("Enter Second Number: "))
sym = input("Enter Symbol: / , * , - , + , % : ")
c = Sen_Cal(a,b)

if sym=="+":
	print(c.add())
elif sym=="-":
	print(c.sub())
elif sym=="*":
	print(c.mul())
elif sym=="/":
	print(c.div())
elif sym=="%":
	print(c.mod())
else :
	print("Try again")
