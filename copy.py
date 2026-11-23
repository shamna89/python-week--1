#COPY
# Copy ennu paranjaal oru list-inte data mattoru variable-il copy cheyyunnath aanu

a = [10, 20, 30]

b = a

print(a)
print(b)
# =[10, 20, 30]
# [10, 20, 30]

# ///////////////////

# b-il change varuthiyal a-yilum change varum.
a = [10, 20, 30]

b = a

b[0] = 100

print(a)
print(b)
# =[100, 20, 30]
# [100, 20, 30]

# //////////////////
#SHALLOW COPY
# , original list-inte purathulla structure maathram separate 
# aakkum. Athinte ullilulla nested list share cheyyum.

import copy

a = [10, 20, [30, 40]]

b = copy.copy(a)

print("Original:", a)
print("Copied:", b)
# =Original: [10, 20, [30, 40]]
# Copied: [10, 20, [30, 40]]
# //////////////////////

# Outer list-il change varuthiyal

import copy

a = [10, 20, [30, 40]]

b = copy.copy(a)

b[0] = 100

print("Original:", a)
print("Copied:", b)
# =Original: [10, 20, [30, 40]]
# Copied: [100, 20, [30, 40]]
# //////////////////////////

# Inner list-il change varuthiyal

#DEEP COPY

# Deep copy ennu paranjaal original object-um athinte ullilulla nested
# objects-um separate aayi copy cheyyunnathaanu. Athukondu copy-il change cheythaal original object-il change varilla.
# import copy

a = [[10, 20], [30, 40]]

b = copy.deepcopy(a)

print("Original:", a)
print("Copied:", b)
# =Original: [[10, 20], [30, 40]]
# Copied: [[10, 20], [30, 40]]
# //////////////////////////


import copy

a = [[10, 20], [30, 40]]

b = copy.deepcopy(a)

b[0][1] = 200

print("Original:", a)
print("Copied:", b)
# =Original: [[10, 20], [30, 40]]
#  Copied: [[10, 200], [30, 40]]

# REAL LYF EXAMPLE

import copy

student1 = {
    "name": "Anu",
    "marks": [80, 90, 85]
}
  
student2 = copy.deepcopy(student1)

student2["marks"][0] = 50

print(student1)
print(student2)
# ={'name': 'Anu', 'marks': [80, 90, 85]}
# {'name': 'Anu', 'marks': [50, 90, 85]}

