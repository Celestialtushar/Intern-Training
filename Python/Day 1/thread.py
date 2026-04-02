import time
from threading import Thread

def fetch(name, delay):
    print(f"Start {name}")
    time.sleep(delay)
    print(f"End {name}")

sources = [("A",2),("B",3),("C",1)]

start = time.time()
for s,d in sources:
    fetch(s,d)
print("Sequential:", time.time()-start)


