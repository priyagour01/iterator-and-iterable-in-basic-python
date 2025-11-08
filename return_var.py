# return : return statement function ko turant exit (band) kar deta h or ek value wapas (return) return karta h jahan se funtion ko call kiya gya tha .
# return ke baad function ke ander ka koi bhi code exucute nhi hota.
# example

def add(a,b):
    return a + b
    print("This will not run")

result = add(2,10)
print(result) 

# second ex.
def square_numbers(nums):
    result = []
    for i in nums:
        result.append(i * i)
    return result
print(square_numbers([1,2,3,4]))    

