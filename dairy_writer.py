# Mini Project : Dairy Writer

def write_dairy():
    entry=input("Write today's diary:")
    with open("dairy.txt",'a')as file:
        file.write(entry + "\n")
    print("Entry saved")

def read_dairy():
    try:
        with open("dairy.txt",'r')as file:
            print("Your dairy:")
            print(file.read())
    
    except FileNotFoundError:
        print("No dairy found yet.")
    
#main
write_dairy()
read_dairy()
