with open("grades.txt","a+") as f :
    f.seek(0)
    data = f.read()
    print(data)
