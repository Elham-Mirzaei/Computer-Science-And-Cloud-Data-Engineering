import threading

counter = 0

lock = threading.Lock()

def increment_counter():
    global counter
    lock.acquire()
    counter += 1
    lock.release()


thread1 = threading.Thread(target=increment_counter)
thread2 = threading.Thread(target=increment_counter)
thread1.start()
thread2.start()
thread1.join()
thread2.join()
print(counter)