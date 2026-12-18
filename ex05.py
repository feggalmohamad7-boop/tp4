c=int(input("entrer l'intervale I= "))
for k in range(1,c+1):
         
         s=0
         k=str(k)
         for i in k:
           s=s+(int(i)**len(k))
           if int(k)==s:
              print(k)
         
    
    