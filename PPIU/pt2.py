# def main():
#     x =1
#     print("Before the call , x is", x)
#     increment(x)
#     print("After the call, x is", x)
# def increment(n):
#     n += 1
#     print("\tn inside the function is", n)
    
# main()
def gcd(n1,n2):
    gcd = 1
    k = 2

    while k <= n1 and k <= n2:
       if n1 % k == 0 and n2 % k == 0:
          gcd = k 
        k += 1

    return gcd 