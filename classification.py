from sklearn import tree
import matplotlib.pyplot as plt

def division(n):
    if n==2:
        return "fails"
    return "Pass"

def classification(n):
    if n<40:
        return 2
    return 1

inputmarks=[50,45,66,7,89,21,39,40,89]
inputmarks.sort()
print(inputmarks)

marks=[[x] for x in inputmarks]
# print(marks)
result=[classification(x) for x in inputmarks]
print(result)
textresult=[division(x) for x in result]
# print(textresult)

classifier=tree.DecisionTreeClassifier()
model=classifier.fit(marks,result)

