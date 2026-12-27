import numpy as np
import matplotlib.pyplot as plt

k,n,p_1,p_2 = 40,60,0.6,0.4
fig = plt.figure()

# Always 1 dollar
times1= np.zeros(2)
for i in range(2):
    
    history = [40]

    init = k
    gain = 0
    counter = 0
    while(init > 0 and init < n):
        gain = np.random.choice(np.array([1,-1]), p=np.array([p_1, 1 - p_1]))
        init+=gain
        history.append(init)
        counter+=1

    times = np.arange(0,counter+1)
    values = np.array(history)
    times1[i] = counter
    plt.plot(times, values, label=f'Sample Path {i}, Stopping time = {counter}')
times1 = np.sum(times1)/2
plt.xlabel('Time')
plt.ylabel('Wealth')
plt.grid()
plt.legend()
plt.savefig('Method1.png')


#Always 2 dollar
times2= np.zeros(2)
fig = plt.figure()
for i in range(2):
    history = [40]

    init = k
    gain = 0
    counter = 0
    while(init > 0 and init < n):
        if(init!=1):
            gain = np.random.choice(np.array([2,-2]), p=np.array([p_2, 1 - p_2]))
            init+=gain
        else: 
            # Fixed: Use p_1 for the forced $1 bet
            gain = np.random.choice(np.array([1,-1]), p=np.array([p_1, 1 - p_1]))
            init+=gain
            
        history.append(init)
        counter+=1

    times = np.arange(0,counter+1)
    values = np.array(history)
    times2[i] = counter
    plt.plot(times, values, label=f'Sample Path {i}, Stopping time = {counter}')
times2 = np.sum(times2)/2
plt.xlabel('Time')
plt.ylabel('Wealth')
plt.grid()
plt.legend()
plt.savefig('Method2.png')


#Uniform Random
times3= np.zeros(2)
fig = plt.figure()
for i in range(2):
    history = [40]

    init = k
    gain = 0
    counter = 0
    while(init > 0 and init < n):
        # Fixed: Only allow a $1 bet if wealth is exactly $1
        chosen_gain = np.random.choice((1, 2)) if init != 1 else 1
        
        if chosen_gain == 1:
            gain = np.random.choice(np.array([1,-1]), p=np.array([p_1, 1 - p_1]))
            init+=gain
            history.append(init)
            counter+=1

        else:
            gain = np.random.choice(np.array([2,-2]), p=np.array([p_2, 1 - p_2]))
            init+=gain
            history.append(init)
            counter+=1


    times = np.arange(0,counter+1)
    values = np.array(history)
    times3[i] = counter
    plt.plot(times, values, label=f'Sample Path {i}, Stopping time = {counter}')
times3 = np.sum(times3)/2
plt.xlabel('Time')
plt.ylabel('Wealth')
plt.grid()
plt.legend()
plt.savefig('Method3.png')


#Threshold
times4= np.zeros(2)
fig = plt.figure(figsize=(20,6))
for threshold in range(2,22,2):
    history = [40]
    init = k
    gain = 0
    counter = 0
    while(init > 0 and init < n): # Fixed overshooting target error
        if(init>=threshold):
            gain = np.random.choice(np.array([2,-2]), p=np.array([p_2, 1 - p_2]))
            init+=gain
            history.append(init)
            counter+=1
        else:
            gain = np.random.choice(np.array([1,-1]), p=np.array([p_1, 1 - p_1]))
            init+=gain
            history.append(init)
            counter+=1

    times = np.arange(0,counter+1)
    values = np.array(history)
    times4[threshold//2 - 1] = counter
    
    plt.plot(times, values, label=f'Sample Path {i}, Stopping time = {counter}')
times4 = np.sum(times4)/2
plt.xlabel('Time')
plt.ylabel('Wealth')
plt.grid()
plt.legend()
plt.savefig('Method4.png')

#Adaptive
fig = plt.figure()
times5 = np.zeros(100)
for i in range(100):
    history = [40]
    init = k
    chosen_gain = 1
    chosen_prob = p_1
    counter = 0
    while(init > 0 and init < n): # Fixed overshooting target error
        gain = np.random.choice(np.array([chosen_gain,-chosen_gain]), p=np.array([chosen_prob, 1 - chosen_prob]))
        if (init==1 or init==59):
            gain = np.random.choice(np.array([1,-1]), p=np.array([p_1, 1 - p_1]))
        init+=gain
        history.append(init)
        counter+=1
        if(gain == 1 or gain==2):
            chosen_prob = p_2
            chosen_gain = 2
        else:
            chosen_prob = p_1
            chosen_gain = 1

    times = np.arange(0,counter+1)
    values = np.array(history)
    times5[i] = counter
    #plt.plot(times, values, label=f'Sample Path {i}, Stopping time = {counter}')
times5 = np.array(times5)
plt.figure()
data = times5
plt.hist(data, bins=10, alpha=0.7, color='blue', edgecolor='black', label='Stopping Times')
plt.xlabel('Stopping Time')
plt.ylabel('Frequency')
plt.title('Distribution of Stopping Times')
plt.legend()
plt.savefig('StoppingTimes_method5.png')

