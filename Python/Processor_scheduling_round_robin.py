# 1.) Declearation:
#process id
pid=[]
#arrival time 
at=[]
#burst time
bt=[]
#waiting time
wt=[]
#turn arround time
tat=[]
#avarage waititng time
awt=0
#avarage turn arround time
atat=0
#total waiting time 
twt=0
#Total turn arround time
ttat=0

#now taking inputs for the program->
# 2.) USER INPUT
n=int(input("No of n:"))
for i in range(n):
    # process id
    pid.append(input(f"Enter {i+1} PID(process id):"))

for i in range(n):
    #arrival time 
    at.append(int(input(f"Enter {i+1} AT(arrival time):")))

for i in range(n):
    #burst time
    bt.append(int(input(f"Enter {i+1} BT(burst time):")))

# 3.) Processing
wt.append(0)
#calculating waiting time
for i in range(1,n+1):
    if i==n:
        break 
    wt.append(wt[i-1]+bt[i-1]-at[i])

#calculating turn arround time
for i in range(0,n):
    tat.append(wt[i]+bt[i])

#calculating total waiting time
for i in range(n):
    twt+=wt[i]

#calculating total turn arround time time
for i in range(n):
    ttat+=tat[i]

# 4.) Output
print("\n")
print('Output for above inputs using... \nROUND ROBINE THEOREM:')
output=["PID","BT","AT","WT","TAT"]
for i in range(5):
    print(output[i],end="      ")
print()   
for i in range(n):
    for j in range(n):
        if i==j:
            print(pid[i],end="       ")
            print(bt[i],end="       ")
            print(at[i],end="       ")
            print(wt[i],end="       ")
            print(tat[i],end="       ")
            break
    print( )        
#now print the atat and awt:
print("ttat(Total turn arround time):",ttat)
print("awt(Total waiting time):",awt)
print("atat(Avarage turn arround time):",ttat/n)
print("awt(Avarage waiting time):",awt/n)
