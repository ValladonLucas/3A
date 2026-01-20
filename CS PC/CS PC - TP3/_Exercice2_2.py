import os, sys

if __name__ == "__main__":
    (sort_grep_r, sort_grep_w) = os.pipe()
    (grep_tail_r, grep_tail_w) = os.pipe()
    
    if os.fork() == 0:

        f = os.open("Exercice1.py", os.O_RDONLY)

        print("Le processus %d : sort < \n" %(os.getpid()))

        os.close(sort_grep_r)
        os.dup2(sort_grep_w, 1)
        os.close(sort_grep_w)
        os.dup2(f, 0)
        os.close(f)

        os.execlp("sort", "sort")



    elif os.fork() == 0:

        print("Le processus %d : grep \n" %(os.getpid()))

        os.close(sort_grep_w)
        os.dup2(sort_grep_r, 0)
        os.close(sort_grep_r)


        os.close(grep_tail_r)
        os.dup2(grep_tail_w, 1)
        os.close(grep_tail_w)



        os.execlp("grep", "grep", "chaine")
   
    
   
    else:

        print("Le processus %d : tail –n 5 > sortie \n" %(os.getpid()))

        s = os.open("sortie", os.O_WRONLY|os.O_CREAT,0o0644)

        os.close(grep_tail_w)
        os.dup2(grep_tail_r, 0)
        os.close(grep_tail_r)
        os.dup2(s, 1)
        os.close(s)


        os.execlp("tail", "tail", "-n 5")


    
