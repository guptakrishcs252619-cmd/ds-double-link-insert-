import matplotlib.pyplot as plt

def linear_probing_insert(hash_size, data):
    hash_table = [None] * hash_size

    for value in data:
        hash_index = value % hash_size
        original_index = hash_index

        while hash_table[hash_index] is not None:
            hash_index = (hash_index + 1) % hash_size

            if hash_index == original_index:
                print("Hash table is full!")
                return hash_table

        hash_table[hash_index] = value

    return hash_table


hash_size = int(input("Enter size of hash table: "))
data_input = input("Enter data (space-separated numbers): ")
data = list(map(int, data_input.split()))

final_table = linear_probing_insert(hash_size, data)

print("\nkrish gupta 085 Final Hash Table:")
for i, v in enumerate(final_table):
    print(f"Index {i}: {v}")


graph_values = [0 if v is None else v for v in final_table]

plt.bar(range(hash_size), graph_values)

plt.xlabel("Hash Table Index")
plt.ylabel("Value")
plt.title("Linear Probing Hash Table")

plt.xticks(range(hash_size))
plt.grid(axis="y")

plt.show()
