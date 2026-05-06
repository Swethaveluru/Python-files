f=open("book.txt",'r')
str=f.read()
L=str.split()
count_char=0
for i in L:
    count_char=count_char+len(i)
print(count_char)
f.close()
