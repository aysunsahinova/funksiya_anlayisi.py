print(7+5)
"""
funksiyalar parametrine gore: parametrli ve parametrsiz
qiymet qaytarmagina gore: qiymet qaytaran ve qiymet qaytarmayan olur
"""
 # 1. bu funksiya qiymet qaytarmayan parametrli funksiyadir
def cemleme(a = 1, b = 1): # bu funksiyanin yaradilmasidir
    print(a+b)

cemleme(6, 9)     # bu funksiyanin cagirilmasidir
cemleme(-78, 25)
# cemleme(10)
# cemleme(10, 6, 25)

def cemleme2(lst):
    summary = 0
    for i in lst:
        summary += i
    print(summary)

lst1 = [5, 7, 6, -4, 10]
cemleme2(lst1)

# 2. qiymet qaytarmayan parametrsiz funksiya
def salamlama():
    print("salam")

salamlama()

# 3. parametrsiz qiymet qaytaran  funksiya
def reqem_oturen():
    return 5

a = 7 * reqem_oturen()
print(a)

def araliq_cemi():
    cem = 0
    for i  in range(11):
        cem += i
    return cem 
print(araliq_cemi())

# 4.parametrli qiymet qaytaran funksiya
def ededin_kvadrati(eded):
    c = eded ** 2
    return c
number = int(input("bir eded daxil edin: "))
a = ededin_kvadrati(number)
print(a + 5)
print(a + 15)