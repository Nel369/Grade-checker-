name = input("Enter your name")
marks =int( input("Enter your marks"))

if marks<0 or marks>100:
	print("invalid marks")
	
elif marks>80:
		print("hongera", name, "umepata grade A , kwahiyo umefahuru")
		
elif marks >70:
		print("hongera", name, "umepata B , umefahuru")
		
elif marks >60:
		print("atleast umepata grade C, umefahuru")
		
elif marks>50:
		print("umepata grade D, lower class level", name ,"ongeza bidii")
		
else:
		print("umepata F")
