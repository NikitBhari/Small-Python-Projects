import multiprocessing
import time

def loop():
    for i in range(100000000):
        pass

# Timing the sequential execution on the main thread
start = time.time()
loop()
loop()
loop()
end = time.time()
print(f"Sequential execution time: {end - start:.5f} seconds")

# Timing the parallel execution using multiprocessing
start = time.time()
processes = []
for _ in range(2):
    p = multiprocessing.Process(target=loop)
    processes.append(p)
    p.start()

loop()
p.join()

end = time.time()
print(f"Multiprocessing execution time: {end - start:.5f} seconds")
