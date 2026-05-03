import gzip
import os
import numpy as np
import matplotlib.pyplot as plt

files = ["sample.txt", "sample1.txt", "sample2.txt"]

original_sizes = []
compressed_sizes = []

# Processesing each file
for file in files:
    with open(file, "rb") as f:
        data = f.read()

    compressed = gzip.compress(data)

    # Saving compressed file
    comp_file = file + ".gz"
    with open(comp_file, "wb") as f:
        f.write(compressed)

    original = os.path.getsize(file)
    compressed_size = os.path.getsize(comp_file)

    original_sizes.append(original)
    compressed_sizes.append(compressed_size)

    print(file, "->", original, "bytes →", compressed_size, "bytes")

# Convert to NumPy arrays
original_arr = np.array(original_sizes)
compressed_arr = np.array(compressed_sizes)

# Compression ratio
ratio = compressed_arr / original_arr

print("\nCompression ratios:")
for i in range(len(files)):
    print(files[i], ":", ratio[i])

print("\nAverage ratio:", np.mean(ratio))

# Best & worst cases
best_index = np.argmin(ratio)
worst_index = np.argmax(ratio)

print("\nBest compression:", files[best_index])
print("Worst compression:", files[worst_index])

# Graph 1: Size Comparison
labels = files
x = np.arange(len(labels))

plt.figure()

plt.bar(x - 0.2, original_arr, width=0.4, label="Original")
plt.bar(x + 0.2, compressed_arr, width=0.4, label="Compressed")

plt.xticks(x, labels)

plt.xlabel("Files")
plt.ylabel("Size (bytes)")
plt.title("File Compression Comparison")
plt.legend()

plt.show()

# Graph 2: Ratio Comparison
plt.figure()

plt.bar(labels, ratio)

plt.xlabel("Files")
plt.ylabel("Compression Ratio")
plt.title("Compression Ratio Comparison")

plt.show()
