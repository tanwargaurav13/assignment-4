# step1 : write user input to file (overwrite mode)
data1 = input("enter first text to write to file: ")
with open ("output.txt", "w") as file:
    file.write (data1 + "\n")
# step2 append more data to the same file 
data2 = input ("enter additional text to append:")
with open ("output.txt", "a") as file :
     file.write(data2 + "\n")

# step 3 : Read and display the final content 
print("\nfinal content of output.txt:")
with open("output.txt", "r") as file:
  for line in file:
      print(line.strip())  