"""class Node():
    def __init__(ram,v):
        ram.d=v
        ram.next=None
t1=Node(25)
t2=Node(50)
t1.next=t2
t3=Node(75)
t2.next=t3
print(t1.d)
print(t2.next.d)

"""
class Node:
    def __init__(self,d):
        self.v=d
        self.next=None

class Linkedlist:
    def __init__(self):
        self.head=None
    def insert(self,d):
        n=Node(d)
        if self.head==None:
            self.head=n
            return self.head
        t=self.head
        while t.next:
            t=t.next
        t.next=n
        return self.head
    def insertatbeg(self,head):
        