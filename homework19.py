# ==========================================
# Homework 19 - Text Editor
# Lecture 19 - Data Structures
# Linked List, Stack, Undo and Redo
# ==========================================


#1. Node კლასის შექმნა
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

# 2. დაკავშირებული სიის კლასის შექმნა
class SinglyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

 #3. სიის ბოლოში ახალი ელემენტის დამატება
    def append(self, data):
        new_node = Node(data)

        # თუ სია ცარიელია
        if self.head is None:
            self.head = new_node
            self.tail = new_node

        #თუ სიაში უკვე არის ელემენტები
        else:
            self.tail.next = new_node
            self.tail = new_node

        #სიის ზომის გაზრდა
        self._size += 1

#4. მითითებულ ინდექსზე ელემენტის დამატება
    def insert_at(self, index, data):

        #ინდექსის შემოწმება
        if index < 0 or index > self._size:
            raise IndexError("Invalid index")

        #თუ ელემენტი სიის ბოლოში ემატება
        if index == self._size:
            self.append(data)
            return

        new_node = Node(data)

        #თუ ელემენტი სიის დასაწყისში ემატება
        if index == 0:
            new_node.next = self.head
            self.head = new_node

        #თუ ელემენტი სიის შუაში ემატება
        else:
            current = self.head

            for i in range(index - 1):
                current = current.next

            new_node.next = current.next
            current.next = new_node

        #სიის ზომის გაზრდა
        self._size += 1

#5. მითითებულ ინდექსზე ელემენტის წაშლა
    def delete_at(self, index):

        #ინდექსის შემოწმება
        if index < 0 or index >= self._size:
            raise IndexError("Invalid index")

        #თუ პირველი ელემენტი იშლება
        if index == 0:
            deleted_node = self.head
            self.head = self.head.next

            #თუ სია დაცარიელდა
            if self.head is None:
                self.tail = None

        #თუ სხვა ელემენტი იშლება
        else:
            current = self.head

            for i in range(index - 1):
                current = current.next

            deleted_node = current.next
            current.next = deleted_node.next

            #თუ ბოლო ელემენტი იშლება
            if deleted_node == self.tail:
                self.tail = current

        #სიის ზომის შემცირება
        self._size -= 1

        #წაშლილი ტექსტის დაბრუნება
        return deleted_node.data

#6. დაკავშირებული სიის იტერაცია
    def __iter__(self):
        current = self.head

        #სიის ყველა ელემენტის თანმიმდევრული გავლა
        while current is not None:
            yield current.data
            current = current.next

#7. ტექსტური რედაქტორის კლასის შექმნა
class TextEditor:
    def __init__(self):

        #ტექსტის შესანახი დაკავშირებული სია
        self.lines = SinglyLinkedList()

        #შესრულებული მოქმედებების სტეკი
        self.undo_stack = []

        #გაუქმებული მოქმედებების სტეკი
        self.redo_stack = []

#8. ტექსტის ბოლოში ახალი ხაზის დამატება
    def add_line(self, text):

        #ახალი ხაზის ინდექსის განსაზღვრა
        index = self.lines._size

        #ხაზის დამატება დაკავშირებულ სიაში
        self.lines.append(text)

        #მოქმედების შენახვა Undo სტეკში
        self.undo_stack.append(("insert", index, text))

        #Redo სტეკის გასუფთავება
        self.redo_stack.clear()

#9. მითითებულ ინდექსზე ხაზის დამატება
    def insert_line(self, index, text):

        #ხაზის დამატება დაკავშირებულ სიაში
        self.lines.insert_at(index, text)

        #მოქმედების შენახვა Undo სტეკში
        self.undo_stack.append(("insert", index, text))

        #Redo სტეკის გასუფთავება
        self.redo_stack.clear()

#10. მითითებულ ინდექსზე ხაზის წაშლა
    def delete_line(self, index):

        #ხაზის წაშლა და წაშლილი ტექსტის შენახვა
        text = self.lines.delete_at(index)

        #მოქმედების შენახვა Undo სტეკში
        self.undo_stack.append(("delete", index, text))

        #Redo სტეკის გასუფთავება
        self.redo_stack.clear()

#11. ბოლო მოქმედების გაუქმება
    def undo(self):

        #თუ Undo სტეკი ცარიელია
        if not self.undo_stack:
            return

        #ბოლო მოქმედების ამოღება
        action, index, text = self.undo_stack.pop()

        #დამატების გაუქმება
        if action == "insert":
            self.lines.delete_at(index)

        #წაშლის გაუქმება
        elif action == "delete":
            self.lines.insert_at(index, text)

        #მოქმედების გადატანა Redo სტეკში
        self.redo_stack.append((action, index, text))

#12. გაუქმებული მოქმედების აღდგენა
    def redo(self):

        #თუ Redo სტეკი ცარიელია
        if not self.redo_stack:
            return

        #ბოლო გაუქმებული მოქმედების ამოღება
        action, index, text = self.redo_stack.pop()

        #დამატების აღდგენა
        if action == "insert":
            self.lines.insert_at(index, text)

        #წაშლის აღდგენა
        elif action == "delete":
            self.lines.delete_at(index)

        #მოქმედების დაბრუნება Undo სტეკში
        self.undo_stack.append((action, index, text))

 #13. ტექსტის დანომრილი ხაზების გამოტანა
    def show(self):

        #ტექსტის ყველა ხაზის თანმიმდევრული გამოტანა
        for number, text in enumerate(self.lines, start=1):
            print(f"{number}: {text}")

#14. პროგრამის შემოწმება

#TextEditor კლასის ობიექტის შექმნა
ed = TextEditor()

#სამი ხაზის დამატება
ed.add_line("A")
ed.add_line("B")
ed.add_line("C")

#B ხაზის წაშლა
ed.delete_line(1)

#წაშლილი B ხაზის დაბრუნება
ed.undo()

#C ხაზის დამატების გაუქმება
ed.undo()

#C ხაზის დაბრუნება
ed.redo()

#ახალი D ხაზის დამატება
ed.add_line("D")

#Redo სტეკი გასუფთავებულია
ed.redo()

#საბოლოო შედეგის გამოტანა
ed.show()

# დამატებითი ტესტი 1 - ცარიელი სტეკები
print("\n--- Test 1: Empty Stacks ---")

editor = TextEditor()

editor.undo()
editor.redo()

print("Test 1: Passed")

# დამატებითი ტესტი 2 - არასწორი ინდექსის შემოწმება
print("\n--- Test 2: Invalid Index ---")

editor = TextEditor()

# ერთი ხაზის დამატება
editor.add_line("Hello")

# არარსებული ინდექსიდან ხაზის წაშლის მცდელობა
try:
    editor.delete_line(5)

except IndexError as error:
    print(error)
    print("Test 2: Passed")

else:
    print("Test 2: Failed")

# დამატებითი ტესტი 3 - Redo სტეკის გასუფთავება
print("\n--- Test 3: Clear Redo Stack ---")

editor = TextEditor()

# ორი ხაზის დამატება
editor.add_line("A")
editor.add_line("B")

# B ხაზის დამატების გაუქმება
editor.undo()

# ახალი C ხაზის დამატება
editor.add_line("C")

# გაუქმებული მოქმედების აღდგენის მცდელობა
editor.redo()

# შედეგის გამოტანა
editor.show()

# Redo სტეკის შემოწმება
if not editor.redo_stack:
    print("Test 3: Passed")
else:
    print("Test 3: Failed")

# დამატებითი ტესტი 4 - მითითებულ ინდექსზე ხაზის დამატება
print("\n--- Test 4: Insert Line ---")

editor = TextEditor()

# ორი ხაზის დამატება
editor.add_line("Hello")
editor.add_line("World")

# კონკრეტულ ინდექსზე ახალი ხაზის დამატება
editor.insert_line(1, "Python")

# შედეგის გამოტანა
editor.show()

# შედეგის შემოწმება
if tuple(editor.lines) == ("Hello", "Python", "World"):
    print("Test 4: Passed")
else:
    print("Test 4: Failed")

# ==========================================
# End of Homework 19
# ==========================================