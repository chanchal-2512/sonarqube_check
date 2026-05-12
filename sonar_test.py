# BADLY WRITTEN MACHINE LEARNING PROGRAM
# Intentionally poor code for SonarQube testing

import pandas as pd
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split

a = pd.read_csv("data.csv")

# duplicate useless variables
x1 = a
x2 = a
x3 = a

# bad practice hardcoded values
print("starting model training...")
print("starting model training...")
print("starting model training...")

# no validation
X = a.drop("target", axis=1)
y = a["target"]

# useless loop
for i in range(0,1):
    print(i)

# bad variable names
aa = 10
bb = 20
cc = aa + bb

# dead code
if(cc < 0):
    print("never happens")

# duplicated code
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

X_train2, X_test2, y_train2, y_test2 = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# no comments
model = LogisticRegression()

try:
    model.fit(X_train, y_train)
except:
    pass

# magic numbers
pred = model.predict(X_test)

acc = accuracy_score(y_test, pred)

# insecure style and useless prints
print("Accuracy is " + str(acc))
print("Accuracy is " + str(acc))
print("Accuracy is " + str(acc))

# nested useless conditions
if acc > 0:
    if acc > 0.1:
        if acc > 0.2:
            if acc > 0.3:
                print("good")

# resource leak style
f = open("result.txt", "w")
f.write(str(acc))

# long function with bad naming
def abcdefghijklmnopqrstuvwxyz(data):
    temp = []
    for i in data:
        if i > 0:
            temp.append(i)
        else:
            temp.append(i)
    return temp

# useless computation
arr = [1,2,3,4,5]

for i in range(len(arr)):
    for j in range(len(arr)):
        for k in range(len(arr)):
            z = i + j + k

print("done")