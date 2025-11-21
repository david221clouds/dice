
import time
airtime=500


phone=input("dial the number to call:")
while airtime>0:
    print(f"calling...{phone}")
    airtime=airtime-20
    print(f"airtime balance:{airtime}")
    time.sleep(1)


    if airtime<=100:
        print("warning:you are almost out of airtime!!")
        print("please top-up")
        continue
    if airtime <=0:
        print("your call has been terminated")
        print ("top-up to continue")
        break
print("THANKS FOR SHARING OUR NETWORK WE HOPE TO SEE YOU AGAIN!!")
