import pickle
from sklearn.naive_bayes import MultinomialNB

# Create dummy ML models
category_model = MultinomialNB()
expense_model = MultinomialNB()

with open("category_model.pkl", "wb") as f:
    pickle.dump(category_model, f)

with open("expense_model.pkl", "wb") as f:
    pickle.dump(expense_model, f)

print("model files created successfully")
