
import random

secret = random.randint(1, 100) 
proposition = 0

while proposition != secret:
	proposition = int(input("Entre ta proposition:"))
	if proposition < secret: 
		print("C'est plus !")
	elif proposition > secret:
		print("C'est moins !")
	else:
		print("Bravo Marie, tu as battu la machine !!") 


