import threading,time
def square(lst):
    for val in lst:
        print("current thread is {} -- square of {} is {}".format(threading.current_thread().name, val,val**2))
        time.sleep(1)

def cubes(lst):
    for val in lst:
        print("Current thread is {} -- cube of {} is {}".format(threading.current_thread().name,val,val**3))
        time.sleep(1)


bt = time.time()
print("Start of program {}".format(threading.current_thread().name))
print("Number of thread before subthread starts {}".format(threading.active_count()))

print("="*50)

lst = [2,4,34,66]
t1 = threading.Thread(target=square,args=(lst,))
t2 = threading.Thread(target=cubes, args=(lst,))

t1.start()
t2.start()

print("Number of thread after subthread starts {}".format(threading.active_count()))
t1.join()
t2.join()
print("="*70)

print("Number of subthread after subthread completes {}".format(threading.active_count()))
print("Started program execution {}".format(threading.current_thread().name))

et = time.time()
print("Start time is {}".format(bt))
print("End time is {}".format(et))

print("Total elapsed time is {} ".format(et-bt))