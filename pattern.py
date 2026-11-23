rows = 5  #namukku 5 rows print cheyyanam.

for i in range(1, rows + 1): #5+1,range(1, 6),range(start, stop)
    for j in range(i): #Ivide i yude value anusarich j repeat cheyyum.- i = 5 → j 5 times repeat cheyyum. j aoru variable anme ahn nammuk ishttamulladh avde kodukam
        print(chr(65 + j), end=" ") 
    print() #Inner loop complete aayal next row-lekku pokanam.
            #Athinu vendiyaanu empty print() use cheyyunnath.       
# output=
# A 
# A B 
# A B C 
# A B C D 
# A B C D E

#print(chr(65 + j), end=" ")=  here we print the alphabet
# Aadyam chr() enthaanennu manasilakkaam.
# Python-il oro character-inum oru number und. Athine ASCII value ennu parayunnu.
# Character	ASCII value
# A	        65
# B	        66
# C         67
# D	        68
# E	        69

# chr() enna built-in function number-ne character aakki maattunnu.

print(chr(65))#=A

chr(65 + j) #Ivide j value change aakumbol alphabet-um change aakum.eg:-

#j	Calculation	  Output
#0	chr(65 + 0)	  A
#1	chr(65 + 1)	  B .................

# end=" " ennu koduthath same line-il alphabets print cheyyanaanu.


