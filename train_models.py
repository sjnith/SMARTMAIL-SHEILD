import pickle
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import MultinomialNB
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import accuracy_score

# Load the dataset (replace with the actual path to your CSV file)
df = pd.read_csv('mail_data.csv', sep=',', encoding='latin-1')

# Check for any extra spaces in column names and remove them
df.columns = df.columns.str.strip()

# Verify the first few rows to check if the dataset is loaded correctly
print(df.head())

# Handle missing data:
# Option 1: Remove rows where 'text' column has NaN values
df = df.dropna(subset=['Message'])

# Option 2: Replace NaN values with an empty string (if you want to keep rows with missing 'text')
# df['text'] = df['text'].fillna('')

# Create features (X) and labels (y)
X = df['Message']  # Email or SMS text
y = df['Category']  # Labels (spam or ham)

# Split data into training and test sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Vectorize the email text using TfidfVectorizer with better parameters
vectorizer = TfidfVectorizer(max_features=3000, stop_words='english', ngram_range=(1, 2))
X_train_vec = vectorizer.fit_transform(X_train)
X_test_vec = vectorizer.transform(X_test)

# Train models
# K-Nearest Neighbors with optimized parameters
knn = KNeighborsClassifier(n_neighbors=3, weights='distance', metric='cosine')
knn.fit(X_train_vec, y_train)
pickle.dump(knn, open('models/knn_model.pkl', 'wb'))

# Decision Tree with better parameters
decision_tree = DecisionTreeClassifier(max_depth=None, min_samples_split=5, class_weight='balanced')
decision_tree.fit(X_train_vec, y_train)
pickle.dump(decision_tree, open('models/decision_tree_model.pkl', 'wb'))

# Logistic Regression with class balancing
logistic_regression = LogisticRegression(max_iter=1000, class_weight='balanced', C=1.0)
logistic_regression.fit(X_train_vec, y_train)
pickle.dump(logistic_regression, open('models/logistic_regression_model.pkl', 'wb'))

# Naive Bayes
naive_bayes = MultinomialNB()
naive_bayes.fit(X_train_vec, y_train)
pickle.dump(naive_bayes, open('models/naive_bayes_model.pkl', 'wb'))

# Random Forest with optimized parameters
random_forest = RandomForestClassifier(n_estimators=100, max_depth=None, class_weight='balanced', random_state=42)
random_forest.fit(X_train_vec, y_train)
pickle.dump(random_forest, open('models/random_forest_model.pkl', 'wb'))

# Support Vector Machine (SVM) with class balancing
svm = SVC(kernel='linear', C=1.0, class_weight='balanced', random_state=42)
svm.fit(X_train_vec, y_train)
pickle.dump(svm, open('models/svm_model.pkl', 'wb'))

# Save the vectorizer
pickle.dump(vectorizer, open('models/vectorizer.pkl', 'wb'))

# Check accuracy of each model
models = {
    'KNN': knn,
    'Decision Tree': decision_tree,
    'Logistic Regression': logistic_regression,
    'Naive Bayes': naive_bayes,
    'Random Forest': random_forest,
    'SVM': svm
}

for name, model in models.items():
    y_pred = model.predict(X_test_vec)
    print(f'{name} Accuracy: {accuracy_score(y_test, y_pred)}')
