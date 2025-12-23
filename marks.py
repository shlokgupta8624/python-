l = {"shlok": 100, "shivam": 90, "ankit": 80, "rahul": 70, "amit": 60 , "john": 50, "doe": 40, 
"alice": 30, "bob": 20, "charlie": 10, "david": 20, "eve": 15, "frank": 25, "grace": 35, 
"heidi": 45, "ivan": 55, "judy": 65, "mallory": 75, "niaj": 85, "oscar": 95, "peggy": 5, 
"trent": 15, "victor": 25, "walter": 35, "xavier": 45, "yvonne": 55, "zara": 65, "quinn": 75, 
"rachel": 85, "sam": 95, "tina": 100, "uma": 10, "vicky": 20, "walt": 30, "xena": 40, 
"yara": 50, "zane": 60, "leo": 70, "mia": 80, "noah": 90, "olivia": 100, "peter": 15, 
"queen": 25, "rose": 35, "steve": 45, "tom": 55, "ursula": 65, "vince": 75, "wanda": 85, 
"xander": 95, "yolanda": 5 ,"zack": 15, "amy": 25, "brian": 35, "cathy": 45, "dan": 55, "ella": 65, 
"fiona": 75, "george": 85, "hannah": 95}

marks = input("Enter the name to see marks: ")

if marks in l:
    score = l[marks]
    print(score)

    if score <= 30:
        print("Fail")

    elif score <= 60:
        print("Third Division")
        print("Good")

    elif score <= 80:
        print("Second Division")
        print("Very Good")

    else:
        print("First Division")
        print("Excellent")

else:
    print("Name not found")