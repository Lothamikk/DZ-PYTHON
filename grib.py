#Задача 1
def average_marks(students):
    result = {}
    for student, marks in students.items():
        if not marks:
            result[student] = 0
        else:
            result[student] = sum(marks) / len(marks)
    return result
print(average_marks({"Анна": [5, 4, 5], "Иван": [3, 4], "Олег": []}))


#Задача 2
def group_by_mark(students):
    result = {}
    for student, mark in students.items():
        result.setdefault(mark, []).append(student)
    return result

print(group_by_mark({"Аня": 5, "Игорь": 4, "Лена": 5}))


#Задача 3
def word_statistics(words):
    result = {}
    for w in words:
        if w in result:
            result[w] = result[w] + 1
        else:
            result[w] = 1
    best_word = ""
    best_score = 0
    for w in result:
        if result[w] > best_score:
            best_word = w
            best_score = result[w]

    return result, best_word
print(word_statistics(["кот", "пёс", "кот", "лиса", "пёс", "кот"]))