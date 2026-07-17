def a():
    print("こんにちは")

a()

name = input("メソポタミア文明？？？？")
print("こんにちは"+name+"さん")

b = 45
if b < 40:
    print ("やせすぎ")
if b > 100:
    print ("太りすぎ")
if b < 100 and b > 40:
    print("ふつう") 


import random
b = 8
for i in range(b):
   r = random.randint(1,6)
   print("こんにちss")

data = [1,0,1,0,1,1]

for i in data:  
    if i == 0:
        print("GO")
    if i ==1:
        print("STOP")

    


det = [[0,1,1,0,1,0],
         [1,0,1,0,1,0],
          [1,1,2,1,1,1]]
   