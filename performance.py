import csv
import os
import matplotlib.pyplot as plt

def save_performance(results):
    os.makedirs("results", exist_ok=True)

    with open("results/performance.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Algorithm", "Execution Time (seconds)"])
        writer.writerows(results)

    names = [x[0] for x in results]
    times = [x[1] for x in results]

    plt.figure(figsize=(9, 5))
    plt.bar(names, times)
    plt.title("Algorithm Performance Analysis")
    plt.xlabel("Algorithms")
    plt.ylabel("Execution Time (seconds)")
    plt.tight_layout()
    plt.savefig("results/runtime.png")
    plt.close()

    print("Performance chart saved in results/runtime.png")
