import pickle
with open("limited.txt","a+b") as fh:
    ind={}    
    opinion="y"
    r=0
    while opinion=="y":
        r+=1
        print(f"enter the details of student no {r}")
        name=input("Enter name :")
        clas=int(input("Enter the class :"))
        ind["name"]=name
        ind["class"]=clas
        opinion=input("Do you want to enter more enteries : " )
        pickle.dump(ind,fh)
    fh.seek(0)
    try:
        print("the whole list of the things written inside is :")
        while True:
            fg=pickle.load(fh)
            print(fg)
    except EOFError:
        print("the file ended")     
    fh.seek(0)
    print("those ones whose name starts with only k:")
    found=False
    try:
        while True:
            stud=pickle.load(fh)
            if stud["name"][0]=="k":
                found=True
                print(stud["name"])
    except EOFError:
        if found==True:
            print("all the names starting with k are written")
        elif found==False:
            print("No word with letter k")
            print("")