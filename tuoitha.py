#more asymptomatic notations yay

a = []
i = 1
count = 0
iterations = 0
b = 0
c = 0
def run(count,b):
    count +=1
    b = input ("number please, type exit to exit")
    iteration_check(a,iterations,count,b,c)
    return count
    

def iteration_check (a,iterations,count,b,c):
    if b == "exit":
        print ("no matter the number of your input, the efficiency doesn't change.")
        print ("Your final iteration amount was ", iterations, "with your last number inputted being ", a[iterations], "and all your inputted numbers being ", a)
    else:
        a.extend (b)
        b = int (b)
        iterations = 0
        for i in range (1, count +1):
            iterations += 1
        print ("the input was equal to ", b)
        print ("iteration = iteration ", iterations)
        run(count,b)
        return iterations

run(count,b)
