from colorama import init, Fore, Style
import time

init()

class CircularQueue:
    def __init__(self, size):
        self.size = size
        self.queue = [None] * size
        self.front = -1
        self.rear = -1

    def is_empty(self):
        return self.front == -1

    def is_full(self):
        return (self.rear + 1) % self.size == self.front

    def loading(self):
        for i in ["-", "\\", "|", "/"]:
            print(Fore.BLUE + "\rProcessing " + i + Style.RESET_ALL, end="")
            time.sleep(0.2)
        print("\r                    \r", end="")

    def enqueue(self, item):
        if self.is_full():
            print(Fore.RED + "Queue is Full!" + Style.RESET_ALL)
            return

        if self.is_empty():
            self.front = 0
            self.rear = 0
        else:
            self.rear = (self.rear + 1) % self.size

        self.queue[self.rear] = item
        self.loading()
        print(Fore.GREEN + f"{item} Enqueued" + Style.RESET_ALL)

    def dequeue(self):
        if self.is_empty():
            print(Fore.RED + "Queue is Empty!" + Style.RESET_ALL)
            return

        item = self.queue[self.front]
        self.queue[self.front] = None

        if self.front == self.rear:
            self.front = -1
            self.rear = -1
        else:
            self.front = (self.front + 1) % self.size

        self.loading()
        print(Fore.GREEN + f"{item} Dequeued" + Style.RESET_ALL)

    def display(self):
        if self.is_empty():
            print(Fore.YELLOW + "Queue is Empty!" + Style.RESET_ALL)
            return

        print(Fore.CYAN + "\nQueue Elements:" + Style.RESET_ALL)

        i = self.front

        while True:
            print(Fore.CYAN + str(self.queue[i]) + Style.RESET_ALL)

            if i == self.rear:
                break

            i = (i + 1) % self.size

    def status(self):
        print(Fore.MAGENTA + f"Front = {self.front}" + Style.RESET_ALL)
        print(Fore.MAGENTA + f"Rear = {self.rear}" + Style.RESET_ALL)


def main():

    size = int(input("Enter Queue Size : "))
    q = CircularQueue(size)

    while True:

        print(Fore.YELLOW + "\n===== CIRCULAR QUEUE MENU =====" + Style.RESET_ALL)
        print("1. Enqueue")
        print("2. Dequeue")
        print("3. Display")
        print("4. Check Empty")
        print("5. Check Full")
        print("6. Front & Rear")
        print("7. Exit")

        choice = int(input("Enter Choice : "))

        if choice == 1:
            item = input("Enter Task : ")
            q.enqueue(item)

        elif choice == 2:
            q.dequeue()

        elif choice == 3:
            q.display()

        elif choice == 4:
            if q.is_empty():
                print(Fore.GREEN + "Queue is Empty" + Style.RESET_ALL)
            else:
                print(Fore.GREEN + "Queue is Not Empty" + Style.RESET_ALL)

        elif choice == 5:
            if q.is_full():
                print(Fore.GREEN + "Queue is Full" + Style.RESET_ALL)
            else:
                print(Fore.GREEN + "Queue is Not Full" + Style.RESET_ALL)

        elif choice == 6:
            q.status()

        elif choice == 7:
            print(Fore.RED + "Program Closed" + Style.RESET_ALL)
            break

        else:
            print(Fore.RED + "Invalid Choice" + Style.RESET_ALL)


if __name__ == "__main__":
    main()
