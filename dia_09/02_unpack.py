# %%

A = 1
B = 5

print(A)
print(B)

# %%

C = A
A = B
B = C

print(A)
print(B)

# %%

# No python
# unpanck - A recebe de B e B recebe de A

B, A = A, B
print(A)
print(B)

# %%

a, b = "teo", [1, 2, 4] # isso é uma tupla de dois elementos
print(a,b)

# %%

a, b, *resto = 1, 2, 3, 4, 4, 5, 6, 643, 23, 34, 2342
print(a, b, resto)


# %%

*resto, a, b = 1, 2, 3, 4, 4, 5, 6, 643, 23, 34, 2342
print(a, b, resto)

# %%

a, *resto, b = 1, 2, 3, 4, 4, 5, 6, 643, 23, 34, 2342
print(a, b, resto)

# %%

a, *resto, b = 1, 2
print(a, b, resto) # fica vazio

# %%

def soma(a, *args):
    total = a + sum(args)
    return total

soma(1,2,4,7)

# %%

def soma_quatro(a,b,c,d):
    return a+b+c+d

values = [1,2,3,4]
soma_quatro(*values)

# %%

soma(*values)