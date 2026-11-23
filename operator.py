# //membership operator
numbers = [10, 20, 30]

print(50 not in numbers)
print(20 not in numbers)
# =True
# False

# with string
name = "Shamnu"

print("S" in name)
print("z" in name)
# //////

text="python is a programming"
print("python" in text)
print("shamna" not in  text)
# =True
# True

# identity operator

a = [10, 20]
b = a

print(a is b)
# =True

# //////
a = [10, 20]
b = [10, 20]

print(a is not b)
# # /////

"==" and "is"
a = [10, 20]
b = [10, 20]

print(a == b)
print(a is b)#its say  they are in same obj the answer is no beacause they are in dif obj(diff arary)
# # =True
# # False