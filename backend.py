import pandas as pd 
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split 
from sklearn.metrics import accuracy_score 
from sklearn.ensemble import RandomForestClassifier

# Global variables initialization
filename = None
cls = None
X = Y = None
X_train = X_test = None
y_train = y_test = None
random_acc = None
clean = 0
attack = 0
total = 0
text = None  # this will be set by frontend


def traintest(train):
    global X, Y, X_train, X_test, y_train, y_test
    X = train.values[:, 0:29] 
    Y = train.values[:, 30]
    X_train, X_test, y_train, y_test = train_test_split( 
        X, Y, test_size=0.3, random_state=0)
    return X, Y, X_train, X_test, y_train, y_test


def generateModel():
    global X, Y, X_train, X_test, y_train, y_test, filename
    train = pd.read_csv(filename)
    X, Y, X_train, X_test, y_train, y_test = traintest(train)
    text.insert("end","Train & Test Model Generated\n\n")
    text.insert("end","Total Dataset Size : "+str(len(train))+"\n")
    text.insert("end","Split Training Size : "+str(len(X_train))+"\n")
    text.insert("end","Split Test Size : "+str(len(X_test))+"\n")


def upload():
    global filename
    filename = "dataset/sample_creditcard.csv"
    text.delete('1.0', "end")
    text.insert("end", filename + " loaded\n")


def prediction(X_test, cls):
    y_pred = cls.predict(X_test) 
    text.insert("end", "Prediction Results:\n\n")
    for i in range(min(20, len(y_pred))):
        if y_pred[i] == 1:
            text.insert("end", f"Transaction {i+1}: Fraud Detected 🚨\n")
        else:
            text.insert("end", f"Transaction {i+1}: Normal ✅\n")
    text.insert("end", "\n")
    return y_pred


def cal_accuracy(y_test, y_pred, details):
    accuracy = accuracy_score(y_test,y_pred)*100
    text.insert("end",details+"\n\n")
    text.insert("end","Accuracy : "+str(accuracy)+"\n\n")
    return accuracy


def runRandomForest():
    global random_acc, cls, X_train, X_test, y_train, y_test
    cls = RandomForestClassifier(
        n_estimators=50,
        max_depth=2,
        random_state=0,
        class_weight='balanced'
    )
    cls.fit(X_train, y_train) 
    text.insert("end","Prediction Results\n\n") 
    prediction_data = prediction(X_test, cls) 
    random_acc = cal_accuracy(y_test, prediction_data,'Random Forest Accuracy')


def predicts(filename_from_user):
    global clean, attack, total, cls
    clean = 0
    attack = 0
    text.delete('1.0', "end")
    test = pd.read_csv("dataset/sample_creditcard.csv")
    test = test.values[:, 0:29]
    total = len(test)
    text.insert("end",filename_from_user+" test file loaded\n")
    y_pred = cls.predict(test) 
    for i in range(len(test)):
        if str(y_pred[i]) == '1.0':
            attack = attack + 1
            text.insert("end","X=%s, Predicted = %s" % (test[i], 'Contains Fraud Transaction Signature')+"\n\n")
        else:
            clean = clean + 1
            text.insert("end","X=%s, Predicted = %s" % (test[i], 'Transaction Contains Cleaned Signatures')+"\n\n")


def graph():
    global total, clean, attack
    height = [total, clean, attack]
    bars = ('Total Transactions','Normal Transaction','Fraud Transaction')
    y_pos = np.arange(len(bars))
    plt.bar(y_pos, height)
    plt.xticks(y_pos, bars)
    plt.show()
