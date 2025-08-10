# program to open , read, and erase a text file 
try:
    #open the file in read mode 
    with open ("sample.txt","r") as file:
         print ("file contents:")
         for line in file:
              print (line.strip())

    # erase the file content by openinng it in write mode 
    with open ("sample.txt","w") as file:
         pass # empty block just truncates the file  
    print ("\nfile comtent erased successfully.")
except FileNotFoundError:
    print("error: 'sample.txt does not exist,")
except Exception as e:
    print (f"an unexpected error occurred:{e}")
