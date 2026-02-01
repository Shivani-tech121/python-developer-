import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import r2_score
#load the dataset

df=pd.read_excel("data.csv.xlsx")

#print(df.head())
#encode 'location' to numeric using labelencoder

#clean columns names
df.columns=df.columns.str.strip().str.lower()

#encode categorical column
le=LabelEncoder()
df["locationindex"]=le.fit_transform(df["location"])
#print(df.head())

#define features and target
X=df[['size','bedroom','locationindex']]#independent variable
Y=df['rent']# dependent variable

#split the dataset
X_train,X_test,Y_train,Y_test=train_test_split(X,Y,test_size=0.2,random_state=42)

#train the linear regression model
model=LinearRegression()
model.fit(X_train,Y_train)

print("Model trained succesfully")

#predictions
Y_pred=model.predict(X_test)

#evaluation
r2=r2_score(Y_test,Y_pred)
print("R**2 score:",r2)


#compare
compare=pd.DataFrame({'Actual rent':Y_test.values,'Prediction rent':Y_pred.astype(int)})
print("\nActual vs Prediction:")
print(compare.head())

#visulation
plt.figure(figsize=(8,5))
plt.scatter(Y_test,Y_pred)
plt.xlabel("Actual rent")
plt.ylabel("Predicted rent")
plt.title("Actual vs Predicted house rent")
plt.show()
