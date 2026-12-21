def is_isomorphic(a: str, b: str) -> bool:
    # Add your code here
    len(set(a)) == len(set(b)) == len(set(zip(a, b)))
    return True
a, b = input().split()
print(is_isomorphic(a, b))
      
      
         
     

