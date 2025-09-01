   #    *
   #   ***
   #  *****
   # *******

def pattern1(n):
       for i in range (n):
           for j in range(i,n):
               print(" ",end="")
           for j in range(i):
               print("*", end="")
           for j in range(i+1):
               print("*", end="")
           print()

pattern1(5)

   #  *******
   #   *****
   #    ***
   #     *

print("_____________________________")

def pattern2(n):
    for i in range (n):
        for j in range(i+1):
            print(" ",end="")
        for j in range(i,n-1):
            print("*", end="")
        for j in range(i,n):
            print("*", end="")
        print()

pattern2(5)


print("_____________________________")
