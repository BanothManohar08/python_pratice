#nested function 
def fun1():
    def fun2():
        return "hello"
    return fun2()+"cse"
print(fun1())