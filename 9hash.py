size = int(input("Enter hash table size: "))

hash_table = [None] * size

def insert(key, value):
    index = key % size
    if hash_table[index] is None:
        hash_table[index] = (key, value)
        print("Inserted successfully")
    else:
        print("Position already occupied")

def delete(key):
    index = key % size
    if hash_table[index] is not None and hash_table[index][0] == key:
        hash_table[index] = None
        print("Deleted successfully")
    else:
        print("Key not found")

def traverse():
    print("Hash Table:")
    for i in range(size):
        print(i, ":", hash_table[i])

while True:
    print("\n1. Insert")
    print("2. Delete")
    print("3. Traverse")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        key = int(input("Enter key: "))
        value = input("Enter value: ")
        insert(key, value)

    elif choice == 2:
        key = int(input("Enter key to delete: "))
        delete(key)

    elif choice == 3:
        traverse()

    elif choice == 4:
        print("Program ended")
        break

    else:
        print("Invalid choice")

print("krish gupta 085")
