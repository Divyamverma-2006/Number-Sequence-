a=int(input("enter the number"))
count=9
d={}
for i in range(1,a+1):
    b=str(i)
    l=len(str(i))
    if l>1:
        am=str(i)
        l1=len(am)
        list = []
        for j in range(l1):
            if count<a:
                count += 1
                print(b[j], count)
                list.append(count)

        d[i]=list
    if l==1:
        print(i)
ch=int(input("enter the place for which you want your number"))
if ch>9:
    m=d.items()
    for i,j in m:
        if ch in j:
            print(i)
if ch<=9:
    print(ch)



