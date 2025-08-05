#region serie fibonacci

# es sin usar DEF, es decir sin funciones
#Fn=f-1 + F-2
# f-1 va a ser "a"
# f-2 va a ser "b"
# Fn resultado final
a,b = 0,1
for i in range(10):
    print(a)
    a,b=b,a+b
    
# 1 a = 1, b = 0+1 = 1
# 2 a = 1, b = 1+1 = 2
# 3 a = 2, b = 1+2 = 3
# 4 a = 3, b = 2+3 = 5
# 5 a = 5, b = 3+5 = 8
# 6 a = 8, b = 5+8 = 13
# 7 a = 13, b = 8+13 = 21
# 8 a = 21, b = 13+21 = 34
# 9 a = 21, b = 21+34 = #
