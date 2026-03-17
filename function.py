# def msg():
#     print("hello world")
# msg()

# search element 7
mylist=[5,2,9,7,5,6]
def searchElement(target):
    for i in range(len(mylist)):
        if target==mylist[i]:
            return i
    return -1
result=searchElement(10)
if result!=-1:
    print("Element is found at index :",result)
else:
    print("Element not found")

