import os,sys, time, random

n=0
for i in range(1,5) :
    fils_pid = os.fork() #1
    if (fils_pid > 0) : #2
        #os.wait() #3
        n = i*2
        break;
#time.sleep(random.randint(1,3))
#print(fils_pid)
print("n = ", n) #4
sys.exit(0)