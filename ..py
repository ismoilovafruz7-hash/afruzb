royhat=["Vini","Belingham","Mbappe"]
royhat.append("Bale")
royhat.append("Benzema")
royhat.append("Cristiano")
print("Yangi royhat: ",royhat)

element=input("Royxatdan ochirmoqchi bolgan ismingizni kiriting: ")
if element in royhat:
    royhat.remove(element)
    print("Yangi royhat: ",royhat)
else:
    print("element royhatda topilmadi")
    print(royhat)

sonlar=[1,0,2,9,3,8,4,7,5,6]
sonlar.sort()
print("O'sish tartibida: ",sonlar)
sonlar.reverse()
print("Teskari tartibda: ",sonlar)

list1=[4,9,2,6,8]
list2=[5,7,3]
qosh_list=list1 + list2
print("Qo'shilgan list: ",qosh_list)

royhat.clear()
print("Tozalangan ro'yhat: ",royhat)