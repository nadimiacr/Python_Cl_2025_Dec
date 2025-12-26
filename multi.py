import threading

def hello():
    print("Hello {}".format(threading.current_thread().name))

def hi():
    print("Hi {}".format(threading.current_thread().name))

def welcome():
    print("Welcome {}".format(threading.current_thread().name))

print("Program execution start {}".format(threading.current_thread().name))


t1 = threading.Thread(target=hello)

t2 = threading.Thread(target=hi)

t3 = threading.Thread(target=welcome)

t1.start()
t2.start()
t3.start()

print("Program execution started {}".format(threading.current_thread().name))