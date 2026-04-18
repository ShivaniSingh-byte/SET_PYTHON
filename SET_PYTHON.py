# PYTHON INBUILT FUNCTIONs :
# s={10,20,30,'python','linux',20,10,'python'}
# s1={10,20,30,'python','linux',20,10,'python'}
# print(s)
# print(type(s))
# print(len(s))
# print(id(s),id(s1))   #different
# print(min(s))  #error
# print(max(s))  #error
# print(sum(s))  #error

# SET METHODS :
# METHODS FOR TWO OR MORE SET REQUIRED :
# s={10,20,30,'python','linux',20,10,'python'}
# s1={10,20,50,'python','linux',50,80,'python','networking'}
# s2={10,20,50,'networking','python','linux',50,80,'python'}
# print(s.union(s1.union(s2)))
# print(s.union(s1))   #combined both the set and remove duplicate values

# print(s.intersection(s1))  #common values

# print(s.difference(s1)) #element present in s but not in s1
# print(s1.difference(s)) #element present in s1 but not in s

# print(s.symmetric_difference(s1)) #dono set me jo comman nhi hn

# s={10,20,30,'python','linux',20,10,'python'}
# s1={10,20,50,'python','linux',50,80,'python','networking'}
# s.intersection_update(s1)
# print(s)
# s.difference_update(s1)
# print(s)
# s.symmetric_difference_update(s1)
# print(s)

# print(s.issubset(s1))
# print(s.issuperset(s1))
# print(s.isdisjoint(s1))

#METHODS ONE SET :
# s={10,20,'python','linux'}
# s1=('networking')
# s=eval(input("Enter any set : "))
# ne=('python')
# s.add(ne)
# print(s)

# s=eval(input("Enter any set : "))
# ne=('python')
# ne=(2,3,4,5)
# s.update(ne)
# print(s)

# s=eval(input("Enter any set : "))
# s.remove('python') #present in set 
# print(s)
# s.remove('python') #not present in set and get error
# print(s)

# s=eval(input("Enter any set : "))
# s.discard('python')
# print(s)

# s={10,20,304,5,3020,2,202,67}
# s.pop()
# print(s)

# s={10,20,'python','networking'}
# s1=s.copy()
# print(s,s1)
# print(id(s),id(s1))

# s={10,20,'python','networking'}
# s.clear()
# print(s)
# del s
# print(s)
