'''class Student:
    def __init__(self):
        self.name=input("enter the name :")
        self.usn=input("enter the usn")
        self.marks=float(input("enter the marks"))
        print("enter the 5 subject marks")
        self.sub1=input("subject 1 :")
        self.sub2=input("subject 2 :")
        self.sub3=input("subject 3 :")
    def display(self):
        print("\n_____________________St udent Details_____________________")
        print("Name :",self.name)
        print("USN :",self.usn)
        print("MARKS :",self.marks)
        print("subjects ,marks  :",self.sub1, self.sub2, self.sub3)
s1=Student()
s1.display()'''
'''# Queue implementation in Python

class Queue():

    def __init__(self, k):
        self.k = k
        self.queue = [None] * k
        self.head = self.tail = -1

    # Insert an element into the queue
    def enqueue(self, data):

        if (self.tail == self.k - 1):
            print("The queue is full\n")

        elif (self.head == -1):
            self.head = 0
            self.tail = 0
            self.queue[self.tail] = data
        else:
            self.tail = self.tail + 1
            self.queue[self.tail] = data

    # Delete an element from the queue
    def dequeue(self):
        if (self.head == -1):
            print("The queue is empty\n")

        elif (self.head == self.tail):
            temp = self.queue[self.head]
            self.head = -1
            self.tail = -1
            return temp
        else:
            temp = self.queue[self.head]
            self.head = self.head + 1
            return temp

    def printQueue(self):
        if(self.head == -1):
            print("No element in the queue")

        else:
            for i in range(self.head, self.tail + 1):
                print(self.queue[i], end=" ")
            print()


# Your Queue object will be instantiated and called as such:
obj = Queue(5)
obj.enqueue(1)
obj.enqueue(2)
obj.enqueue(3)
obj.enqueue(4)
obj.enqueue(5)
print("Initial queue")
obj.printQueue()

obj.dequeue()
print("After removing an element from the queue")
obj.printQueue()
'''

class circularqueue():
    def __init__(self,k):
        self.k=k
        self.q=[None]*k
        self.h=self.t=-1
    def enqueue(self,d):
        if((self.t+1)%self.k==self.h):
            print("the queue is full\n")
        elif(self.t==-1):
            self.t=0
            self.h=0
            self.q[self.t]=d
        else:
            self.t=(self.t+1)%self.k
            self.q[self.t]=d
    def dequeue(self):
        if(self.h==-1):
            print("empty queue\n")
        elif(self.h==self.t):
            temp=self.q[self.h]
            self.h=-1
            self.t=-1
            return temp
        else:
            temp=self.q[self.h]
            self.h=(self.h+1)%self.k
            return temp
    def printqueue(self):
        if(self.h==-1):
            print("no element in the queue")
        elif(self.t>=self.h):
            for i in range(self.h ,self.t+1):
                print(self.q[i],end=' ')
            print()
        else:
            for i in range(self.h,self.k):
                print(self.q[i],end=' ')
            for i in range(0,self.t+1):
                print(self.q[i],end=' ')
c1=circularqueue(7)
c1.enqueue(2)
c1.enqueue(4)
c1.enqueue(6)
c1.enqueue(8)
c1.enqueue(10)
c1.enqueue(12)
c1.enqueue(14)
print("the queue after the enqueue operation is:")
c1.printqueue()
print("after dequeue")
c1.dequeue()
c1.dequeue()
c1.printqueue()




        