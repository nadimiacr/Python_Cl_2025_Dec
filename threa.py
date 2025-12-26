import threading
t = threading.current_thread()

tname = t.name
print("Name of thread is {}".format(tname))

tnamee = threading.current_thread().name
print("Name of thread is {}".format(tnamee))