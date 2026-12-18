n=int(input("entrer un entier: "))
for i in range(1,n):
  s=0
  for a in range(1,i):
        if i%a== 0 :
          s+=a
  if s==i:
      print(i)


 
   
        