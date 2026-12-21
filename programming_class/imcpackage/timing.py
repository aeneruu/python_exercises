import time
def timing(func):
    start_time=time.time()
    func()
    duration=time.time() - start_time
    print(f"the execution duration was {duration} seconds")
    return duration

def average_timing(func, reps=10):
    timings=[]
    for _ in range(reps):
        timings.append(timing(func))
    print(f"avg timing={sum(timings )}")
    return