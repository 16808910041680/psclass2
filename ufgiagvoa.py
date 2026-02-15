def timecalc (n):
    iteration = 0 
    for i in range (0,n):
        for j in range (0,n):
            print ("*", end = " ")
            iteration +=1
        print ("")
    print ("When n = ", n, "iterations =", iteration)

timecalc (5)
timecalc (1831)
timecalc (54789)

print ("when n, time = n*2")