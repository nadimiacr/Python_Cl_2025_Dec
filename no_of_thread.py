import threading

print("Current thread is {}".format(threading.current_thread().name))
print("No of thread active is {}".format(threading.active_count()))


