fileName=input('enter the file name to read: ')
try:
    with open(fileName,'r') as file:
        print('file content:\n')
        print(file.read())
except FileNotFoundError:
    print("Error: file not found")
except PermissionError:
    print("Error: you dont have permission to read this file")
except Exception as e:
    print(f"unexpected error: {e}")                
