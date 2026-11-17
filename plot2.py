import numpy as np
import matplotlib.pyplot as plt
import csv


header = []
data = []
header2 = []
data2 = []
filename = 'spektrum_etter_2.csv'


with open(filename) as csvfile:
    csvreader = csv.reader(csvfile)


    header = next(csvreader)
    for datapoint in csvreader:
        values = [float(value) for value in datapoint]
        data.append(values)
        

time = [(p[0]) for p in data]
ch1 = [(p[2]) for p in data]
ch2 = [(p[3]) for p in data]

frekvens1 = [p[0] for p in data]


plt.plot(time, ch2)
plt.plot(time, ch2, color='blue')
plt.axvline(x=1280, color='firebrick', linestyle='--')
#plt.savefig('spektrum.png', dpi=500) 
plt.grid()
plt.xlabel("Frekvens [Hz]")
plt.ylabel("dB")
plt.xlim(20,20000)
plt.show()


#fig, (channel1, channel2) = plt.subplots(2,1) #2 rader, 1 kolonne
#fig.suptitle('Frekvensrespons til realisert 4. ordens butterworth-filter')
#channel1.plot(time, ch2) #Bruk labels med legend()
#channel2.plot(time, ch1)
#channel1.set_xlim(1000, 100000)
#channel2.set_xlim(1000, 100000)




#plt.savefig('filnavn2.png', dpi=500)



fig, (ax1, ax2) = plt.subplots(2,1) #1 rad, 1 kolonne
plt.subplots_adjust(hspace=0.5)
#ax1.plot(time, ch2, color = 'firebrick')
ax1.plot(time,ch2, color = 'dodgerblue') # Bruk labels med legend()
#ax1.plot(frekvens1, kaskade, color='dodgerblue', label='Kaskade')
ax2.plot(time, ch1, color = 'dodgerblue' )
#ax.plot(time,ch2, label = 'ch2', color='hotpink', )
#ax1.legend(loc='upper right')

ax1.set_title('Amplituderespons')
ax1.set_xlabel('Frekvens [Hz]')
ax1.set_ylabel('dB')
ax1.axvline(x=1280, color='firebrick', linestyle='--')
ax1.text(1280, 0.05, "1280Hz", rotation=90, color='firebrick',
             transform=ax1.get_xaxis_transform(),
             ha='right', va='bottom', fontsize=10)
ax1.set_xlim(left=20, right=20000)


ax2.set_title('Faserespons')
ax2.set_xlabel('Frekvens [Hz]')
ax2.set_ylabel('Fase °')
ax2.axvline(x=1280, color='firebrick', linestyle='--')
ax2.text(1280, 0.2, "1280Hz", rotation=90, color='firebrick',
             transform=ax2.get_xaxis_transform(),
             ha='right', va='bottom', fontsize=10)
ax2.set_xlim(left=20, right=20000)

ax2.grid(True) 
ax1.grid(True) 


#plt.savefig('54_7_2.png', dpi=500)
plt.show()


