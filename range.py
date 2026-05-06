fout=open("book.txt",'w')
n=int(input("How many records you want to write in a file ? :"))
for i in range(n):
    print("Enter details of record :",i+1)
    title=input("Enter the title of book :")
    price=float(input("Enter price of the book: "))
    record=title+" , "+str(price)+'\n'
    fout.write(record)
fout.close()
with open("book.txt","r") as f:
    print(f.read())
