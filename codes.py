# codes
# naive search
'''
first = "ABABBABCAAB"
second = "ABC"

n = len(first)
m = len(second)

for i in range(n - m + 1):
    if first[i:i+m] == second:
        print(i)
'''
first = "ABABBABCAAB"
second = "ABC"

m = len(first)
n = len(second)
def F_hars(s):
    d = 0
    for j in range(n):
        d = d + ord(s[n-j-1]) * (10**j)
    return d
def hars(old_hash, out, incoming):
    new_hash = ((old_hash - ord(out) * (10**(n-1))) * 10 + ord(incoming))
    return new_hash
f_hars = F_hars(second)
old_hash = F_hars(first[:n])
for i in range(m-n+1):
    if old_hash == f_hars:
        if first[i:i+n] == second:
            print(i)
    if i < m-n:
        out = first[i]
        incoming = first[i+n]
# way 2
'''
first = "ABABBABCAAB"
second = "ABC"

m = len(first)
n = len(second)
base = 256  # ASCII üçün baza
q = 101     # Sadə ədəd (modulo)

# base^(n-1) % q dəyərini əvvəlcədən bir dəfə hesablayırıq
h = pow(base, n - 1, q)

def F_hars(s):
    d = 0
    for ch in s:
        d = (d * base + ord(ch)) % q
    return d

def hars(old_hash, out, incoming):
    new_hash = (old_hash - ord(out) * h) * base + ord(incoming)
    return new_hash % q  # Python-da mənfi ədədin modulu avtomatik müsbət çıxır

f_hars = F_hars(second)
old_hash = F_hars(first[:n])

for i in range(m - n + 1):
    if old_hash == f_hars:
        if first[i:i+n] == second:
            print(i)
    if i < m - n:
        out = first[i]
        incoming = first[i + n]
        old_hash = hars(old_hash, out, incoming)
      
        old_hash = hars(old_hash, out, incoming)
'''
