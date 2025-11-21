import time
data=450


phone=input ("dial the web site to browse:")
while data>0:
    print(f"browsing...{phone}")
    data=data-50
    print(f"data remaining:{data}")
    time.sleep(1)



    if data<=150:
        print("warning ur data package is almost up!!")
        print("please top-up")
        continue
    if data<=0:
        print("your data package has expired")
        print ("buy a different package to continue")
        break
print ("thanks for your time,bye.!")
