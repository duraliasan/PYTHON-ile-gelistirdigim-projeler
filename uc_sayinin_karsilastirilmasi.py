x = input("Ilk sayiyi giriniz: ")
y = input("Ikinci sayiyi giriniz: ")
z = input("Ucuncu sayiyi giriniz: ")
if x<y:
	if x<z:
		if y<z:
			print("{}<{}<{}".format(x,y,z))
		elif z<y:
			print("{}<{}<{}".format(x,z,y))
		else:
			print("{}<{}={}".format(x,y,z))
	elif z<x:
		print("{}<{}<{}".format(z,x,y))
	else:
		print("{}={}<{}".format(x,z,y))
elif y<x:
	if z<x:
		if y<z:
			print("{}<{}<{}".format(y,z,x))
		elif z<y:
			print("{}<{}<{}".format(z,y,x))
		else:
			print("{}={}<{}".format(z,y,x))
	elif x<z:
		print("{}<{}<{}".format(y,x,z))
	else:
		print("{}<{}={}".format(y,z,x))

		