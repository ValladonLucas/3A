import os,sys

if os.fork() == 0 :
    os.execlp("ls" , "ls" , "-l" )
else :
    os.execlp("ls" , "ls" , "-l" )
 