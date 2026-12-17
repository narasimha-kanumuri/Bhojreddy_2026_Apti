'''printf("",...)

int fun(*ptr,...){}

def fun(a,b):
    pass

fun(b=10,a=5); fun(5,b=10)
#fun(a=10,5)

def fun1(a,b,/):
    pass

fun1(100,200)              #fun1(b=200,a=100)

def fun2(a,b,/,c,d,*,e,f):
    pass

fun2(10,20,30,f=40,d=50,e=60)

range'''



x=10
#print(x.__doc__)

#help(x)

import math
help(math)