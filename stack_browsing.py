#browsing history
back=[]
forward=[]
current=""
while True:
    print("\n 1.visit")
    print("2.Back")
    print("3.Forward")
    print("4.Display History")
    print("5.Exit")
    ch=int(input("enter choice:"))
    if ch==1:
        website=input("enter website:")
        if current!="":
            back.append(current)
        current=website
        forward.clear()
        print("visited:",current)
    elif ch==2:
        if back:
            forward.append(current)
            current=back.pop()
        else:
            print("No previous website")
    elif ch==3:
        if forward:
            back.append(current)
            current=forward.pop()
        else:
            print("No forward website")
    elif ch==4:
        with open("history.txt",'w') as f:
            for site in back:
                f.write(site+"\n")
            if current:
                f.write(current+"\n")
            for site in forward:
                f.write(site+"\n")
        with open("history.txt",'r') as f:
            print(f.read())
    elif ch==5:
        print("exit")
        break
    else:
        print("wrong choice")
