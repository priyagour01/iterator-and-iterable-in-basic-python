# iterator: iterator ek esa object hota h jo iterable se ek ek elemnets nikal kr deta h
# jab tak elements khatam na ho jaye.
# iterator banane ke liye iter() function use krte h, or next value ke liye next() function
# example
nums = [10,20,30,40]
it = iter(nums)
print(next(it))
print(next(it))
print(next(it)) 
print(next(it)) 
# print(next(it))   #StopIteration error