total=0
contador=0
for i in range (1,3):
    for j in range (1,4):
        suma=i+j
        print(i,"+",j,"=",i+j)
        total+=suma
        contador+=1
print(total)
print(contador)