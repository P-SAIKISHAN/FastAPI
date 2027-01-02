import time 
from timeit import default_timer as timer

def run_task(name, seconds):
    print(f"Task {name} started at: {timer()}")
    time.sleep(seconds)
    print(f"Task {name} completed at: {timer()}")


start = timer()
run_task("A", 2)        
run_task("B", 3)
run_task("C", 1)
print(f"Total time taken: {timer() - start:2f}s")   
 