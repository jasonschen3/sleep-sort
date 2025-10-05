import time
import threading

arr = [30, 20, 25, 10, 35]
result = []

def _wait_and_add(result, element):
    time.sleep(element / 10)
    result.append(element)

def sleep_sort(arr, result):
    threads = []
    while arr:
        worker = threading.Thread(target=_wait_and_add, args=(result, arr.pop()), daemon=True)
        worker.start()
        threads.append(worker)

    # Wait for all threads to finish before returning
    for worker in threads:
        worker.join()

print(arr)
sleep_sort(arr, result)
print(result)
    

    