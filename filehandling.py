#file handling operations

#11. Create
#Puthiya file create cheyyuka

file = open("student.txt", "x")
file.close()

# /////////////////
#2. Read
#File-il already ulla data vayikkuka.data read cheyyaan "r" mode use cheyyunnu.

with open("student.txt", "r") as file:
    data = file.read()
    print(data)

# ////////////////////    
#3. Write
#File-il data ezhuthuka. "w" mode old content overwrite cheyyum.

with open("student.txt", "w") as file:
    file.write("Name: Shamnu\n")
    file.write("Mark: 90")

# ///////////////    
#4. Append
#Existing data delete cheyyaathe file-inde end-il puthiya data add cheyyuka.

with open("student.txt", "a") as file:
    file.write("\nAge: 21")

# ///////////////////////    
# 5. Delete
# File remove cheyyuka.

import os

os.remove("student.txt")