ch=input("entrer un caractere 1: ")
hh=input("entrer un caractere 2: ")
trouve=False
index=-1



for i in range (len(ch)-len(hh)+1):
    c=1
    for j in range (len(hh)):
       if ch[i+j]!=hh[j]:
        
           c=0
           continue 
    if c==1:
        trouve=True
        index=i
        break
if trouve==True:  
    print("le caractere'{}' est trouvé à l'index: {}".format(hh, index))