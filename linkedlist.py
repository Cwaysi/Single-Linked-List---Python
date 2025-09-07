

class MyNode():
    def __init__(self, data=None, next=None):
        self.data = data
        self.next = next

class Lstval():
    def __init__(self):
        self.head = None

    def insertval(self, dataa):
        if self.head == None:
            self.head = MyNode(dataa, None)
            return
        else:
            lltt = self.head
            while lltt:
                if lltt.next == None:
                    lltt.next = MyNode(dataa, None)
                    break
                lltt = lltt.next
    

    def prnt(self):
        if self.head != None:
            llt = self.head
            stng = ""
            while llt:
                stng = stng+ str(llt.data) + " --> "
                llt = llt.next
            print(stng + "Null")
    
    def convert(self, values=None):
        # i = 0
        for i in values:
            self.insertval(i)

    def get_length(self):
        count = 0
        lltt = self.head
        while lltt != None:
            count += 1
            lltt = lltt.next
        return count
    
    def removeitem(self, indx):
        if indx < 0 or indx > self.get_length() - 1:
            print("Invalid index or index out of range")
            return
        if indx == 0:
            self.head = self.head.next
            return
        
        prev = None
        lltt = self.head
        count = 0
        while lltt != None:
            if indx == count:
                prev.next=lltt.next
                return
            count += 1
            prev = lltt
            lltt = lltt.next
    
    def insertitem(self, indx, valu):
        if indx < 0 or indx > self.get_length():
            print("Invalid index or index out of range")
            return
        if indx == 0 and self.head is None:
            self.insertval(valu)
            return 
        
        if indx > self.get_length() - 1:
            lltt = self.head
            while lltt:
                if lltt.next == None:
                    lltt.next = MyNode(valu, None)
                    return
                lltt = lltt.next
            return
        
        prev = None
        lltt = self.head
        count = 0
        while lltt != None:
            if indx == count:
                newnode = MyNode(valu, None)
                prev.next = newnode
                newnode.next = lltt
                return
            count += 1
            prev = lltt
            lltt = lltt.next

if __name__ == "__main__":
    lst = Lstval()
    lst.convert([1,5,7,6,4,3])
    print(type(lst))
    print("Length of the linked list is ", lst.get_length())
    lst.prnt()
    lst.removeitem(1)
    lst.prnt()
    lst.insertitem(2, 16)
    lst.prnt()
    lst.insertitem(6, 10)
    lst.prnt()
