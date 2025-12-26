import threading
t = threading.current_thread().name
print(t)

import threading

def hi():
    print("Hello executed by {}".format(threading.current_thread().name))

def hello():
    print(f'Hello executed by {threading.current_thread().name}')

def welcome():
    print("welcome executed by {}".format(threading.current_thread().name))

