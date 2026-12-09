a = 3
b = 5
c = 40
d = 10

e = a + b
f = d - a
g = (c + a**2)**(1/(d/b))
h = c / e
i = a + a

if a > b:
    print("a er større enn b")

if c < d:
    print("c er mindre enn d")

if e == f:
    print("e er lik f")

if g != h:
    print("g er ikke lik h")

if e >= a: 
    print("e er større enn eller lik a")

if h <= c:
    print("h er mindre enn eller lik c")   

if f == g:
    print("f er lik g")

if h == b:
    print("h er lik b"),

if h <=d and f >= g:
    print("h er mindre enn eller lik d og f er større enn eller lik a")

a = a + b # hva gjør denne linja?

if a < b:
    print("a er mindre enn b")
elif c > d:
    print("c er større enn d")
elif e != f:
    print("e er ikke lik f")
else:
    print("Ingen av betingelsene var sanne")
