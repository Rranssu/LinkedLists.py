#this module is coded by Rranssu (https://github.com/Rranssu). Feel free to use my modules but please give me credit though (UwU)
#linkedlist.py version 1.0
#this is the first official working version of the linked list module
#See Changelog for more details
class Node: #Node declaration
    def __init__(self, data):
        self.data = data
        self.next = None
        #I'm tired of coding this shi.. Yeubo!! I need a Hug!!!
class linkedlist:
    def __init__(self):
        self.first_Node = None
    
    
    def add(self, data): #add the first node to the current lists (Moves the existing head to next and add it self as the first)
        new_Node=Node(data)
        new_Node.next = self.first_Node
        self.first_Node = new_Node
        
    def insert(self,previous_node ,insert_data):#insert after a specific Node (insert can be used as append. type the last node as the prevous node and it will auto append)
        current_node = self.first_Node
        if current_node == None:
                print('No Node in this list Can\'t Insert (Try add)', end=' ')
                return
        
        while current_node.data != previous_node:
            current_node = current_node.next
            if current_node == None:
                print(previous_node + ' is not in the list')
        
        new_node = Node(insert_data)
        new_node.next = current_node.next
        current_node.next = new_node
        
    def delete(self, data): #deletes a node in the list (it could be the first or anything on the lists)
        
        if self.first_Node is None: 
            return
        if self.first_Node.data == data:
            self.first_Node = self.first_Node.next
        current_node = self.first_Node
        while current_node.next:
            if current_node.next.data == data:
                current_node.next = current_node.next.next
                return
            current_node = current_node.next
        
    def show(self): #displays Every Node in the list
        current_node = self.first_Node
        print('[ ', end='')
        while current_node :
            if current_node.next:
                print(current_node.data, end=', ')
            elif current_node.next == None:
                print(current_node.data, end=' ')
            current_node = current_node.next
        print('] ')