q= [ ["which lsnguage  was used to crete ff ? "
"python", "java", "c++", "ruby", "c++",2],
["which is the most popular language in 2024 ?"
"python", "java", "c++", "ruby", "python",1],
["which is the most popular language in 2023 ?"
   "python", "java", "c++", "ruby", "python",
   3],
["which is the most popular language in 2022 ?"
    "python", "java", "c++", "ruby", "python",
2],
["which is the most popular language in 2021 ?"
    "python", "java", "c++", "ruby", "python",
4],
   ]

level = [100,200,300,400,500]    

for i in range(len(q)):
    print(f"for {level[i]} points")
    print(q[i][0])
    print("1.",q[i][1])
    print("2.",q[i][2])
    print("3.",q[i][3])
    print("4.",q[i][4])
    ans = int(input("enter the answer:"))
    if ans == q[i][5]:
        print("your answer is correct")
        print(f"you won {level[i]} points")
    else:
        print("your answer is wrong")
        print(f"the correct answer is {q[i][q[i][5]]}")
        break
