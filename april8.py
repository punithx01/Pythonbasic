
'''class Node:
    def __init__(self,val):
        self.val=val
        self.next=None
class cll():
        def __init__(self):
             self.head=None
        def insert(self,val):
            newnode= Node(val)
            if self.head==None:
                self.head=newnode
            else:
                t=self.head
                while t.next!=self.head:
                    t=t.next
                t.next=newnode
                newnode.next=self.head
            
                 
        h=cll
        while(h!=None):
            h=h.next
        h=cll'''
class Node:
    def __init__(self,val):
        self.val=val
        self.next=None
        self.prv=None
class Dll:
    def __init__(self):
        self.head=None
    def insert(self,val):
        nn=Node(val)
        if self.head==None:
            self.head=nn
        else:
            temp=self.head
            while(temp.next):
                temp=temp.next
            temp.next=nn
            nn.prv=temp
    def display(self):
        temp = self.head
        while temp:
            prv_val = temp.prv.val if temp.prv else "None"
            print(f"Val: {temp.val}, Prev: {prv_val} > ", end="")
            temp = temp.next
        print("None")
    def displayrev(self):
        prv=None
        temp=self.head
        while temp:
            temp=self.head.next
            self.head.next=prv
            prv=self.head
            self.head=temp

            print( self.head.val,end=' <')if(self.head)   else print(None)
dll = Dll()
dll.insert(100)
dll.insert(200)
dll.insert(300)
dll.display() 
dll.displayrev()

