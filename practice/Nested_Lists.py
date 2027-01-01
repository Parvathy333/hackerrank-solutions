if __name__ == '__main__':
    students=[]
    for _ in range(int(input())):
        name = input()
        score = float(input())
        students.append([name, score])
    s=sorted(list(set([i[1] for i in students])))[1]
    print("\n".join([i[0] for i in sorted(students) if s==i[1]]))
