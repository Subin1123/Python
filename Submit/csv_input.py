kor_scores=[]
eng_scores=[]
math_scores=[]
with open("scores.csv", "r",encoding="utf-8") as file:

    for line in file:
        name,kor,eng,math=line.strip().split(',')
        # print(name,kor,eng,math)
    
        if kor.isdigit():
            kor_scores.append(int(kor))
        if eng.isdigit():
            eng_scores.append(int(eng))
        if math.isdigit():
            math_scores.append(int(math))
        try:
            kor = int(kor)
            eng = int(eng)
            math = int(math)
        except:
            continue   
        
        total = kor + eng + math
        avg = total / 3

        print(name, "총점:", total, "평균:",round(avg,2))
       

print('국어 - 평균:', sum(kor_scores)/len(kor_scores),', 최고점:', max(kor_scores), ', 최저점:', min(kor_scores))
print('영어 - 평균:', sum(eng_scores)/len(eng_scores),', 최고점:', max(eng_scores), ', 최저점:', min(eng_scores))
print('수학 - 평균:', sum(math_scores)/len(math_scores),', 최고점:', max(math_scores), ', 최저점:', min(math_scores))

import csv

results = []

with open("scores.csv", "r", encoding="utf-8") as file:
    for line in file:
        name, kor, eng, math = line.strip().split(',')

        try:
            kor = int(kor)
            eng = int(eng)
            math = int(math)
        except:
            continue

        total = kor + eng + math
        avg =round(total / 3,2)

        results.append([name, total, avg])

with open("result.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)

    writer.writerow(["이름", "총점", "평균"])

    for r in results:
        writer.writerow(r)
        
    



