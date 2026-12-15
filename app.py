import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

# Sample data - Study Hours vs Marks
data = {'Hours': [1,2,3,4,5,6,7,8,9,10],
        'Marks': [20,35,40,50,60,65,75,85,90,95]}
df = pd.DataFrame(data)

X = df[['Hours']]
y = df['Marks']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = LinearRegression()
model.fit(X_train, y_train)

print("Accuracy:", model.score(X_test, y_test))
print("If you study 7.5 hours, predicted marks:", model.predict([[7.5]])[0])
print("Project Working Successfully!")