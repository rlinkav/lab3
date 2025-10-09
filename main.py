grades=input("grades: ").split()
grades=list(map(str,grades))
if grades.count("2")> 1 :
    print("Отчислен")
else :
    print("Учится")
