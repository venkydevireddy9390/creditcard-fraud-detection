from tkinter import *
from tkinter import filedialog
import backend  # import all backend logic

main = Tk()
main.title("Credit Card Fraud Detection")
main.geometry("1300x1200")

# Pass frontend text widget reference to backend
font = ('times', 16, 'bold')
title = Label(main, text='Fraudvision:Offline Credit Card Fraud Detection With Interactive Random Forest Analytics')
title.config(bg='black', fg='dodger blue')  
title.config(font=font)           
title.config(height=3, width=120)       
title.place(x=0,y=5)

font1 = ('times', 12, 'bold')
text=Text(main,height=20,width=150)
scroll=Scrollbar(text)
text.configure(yscrollcommand=scroll.set)
text.place(x=50,y=120)
text.config(font=font1)

# Give backend access to text widget
backend.text = text

font1 = ('times', 14, 'bold')

uploadButton = Button(main, text="Upload Credit Card Dataset", command=backend.upload,
                      bg="lightseagreen",fg="white", activebackground="teal", activeforeground="white")
uploadButton.place(x=50,y=550)
uploadButton.config(font=font1)  

modelButton = Button(main, text="Generate Train & Test Model", command=backend.generateModel,
                     bg="royalblue",fg="white", activebackground="navy", activeforeground="white")
modelButton.place(x=350,y=550)
modelButton.config(font=font1) 

runrandomButton = Button(main, text="Run Random Forest Algorithm", command=backend.runRandomForest,
                         bg="darkorange",fg="black", activebackground="chocolate", activeforeground="white")
runrandomButton.place(x=650,y=550)
runrandomButton.config(font=font1) 

def pick_file_and_predict():
    filename = filedialog.askopenfilename(initialdir="dataset")
    backend.predicts(filename)

predictButton = Button(main, text="Detect Fraud From Test Data", command=pick_file_and_predict,
                       bg="mediumorchid",fg="black", activebackground="purple", activeforeground="white")
predictButton.place(x=50,y=600)
predictButton.config(font=font1) 

graphButton = Button(main, text="Clean & Fraud Transaction Detection Graph", command=backend.graph,
                     bg="goldenrod",fg="black", activebackground="darkgoldenrod", activeforeground="white")
graphButton.place(x=350,y=600)
graphButton.config(font=font1)

exitButton = Button(main, text="Exit", command=exit,
                    bg="firebrick",fg="white", activebackground="darkred", activeforeground="white")
exitButton.place(x=770,y=600)
exitButton.config(font=font1) 

main.config(bg='LightSkyBlue')

backend.upload()  # automatically load dataset

main.mainloop()
