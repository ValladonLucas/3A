import os, sys

if os.fork() == 0:
    os.execlp("who", "who")
elif os.fork() == 0:
    os.execlp("ps", "ps")
else:
    os.execlp("ls", "ls", "-l")