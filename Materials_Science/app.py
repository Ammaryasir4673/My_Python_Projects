
import streamlit as st
import pandas as pd
import joblib

from sklearn.base import clone

# Load saved model and training data
best_model = joblib.load("steel_rf_model.pkl")

X_train, y_train = joblib.load("training_data.pkl")

st.title("Steel Yield Strength Predictor")

# Store the active model
if "model" not in st.session_state:
    st.session_state.model = best_model

# Hyperparameter selection
st.sidebar.header("Hyperparameter Tuning")

n_estimators = st.sidebar.slider(
    "Number of Trees", 10, 500, 100
)

max_depth = st.sidebar.slider(
    "Maximum Depth", 1, 100, 20
)

min_samples_split = st.sidebar.slider(
    "Minimum Samples Split", 2, 20, 2
)

min_samples_leaf = st.sidebar.slider(
    "Minimum Samples Leaf", 1, 20, 1
)

max_features = st.sidebar.selectbox(
    "Maximum Features", [1.0, "sqrt", "log2", 0.5]
)

criterion = st.sidebar.selectbox(
    "Criterion", ["squared_error", "absolute_error"]
)

bootstrap = st.sidebar.checkbox(
    "Bootstrap", value=True
)

# Train model with selected hyperparameters
if st.sidebar.button("Train Model"):

    model = clone(best_model)

    model.set_params(
        n_estimators=n_estimators,
        max_depth=max_depth,
        min_samples_split=min_samples_split,
        min_samples_leaf=min_samples_leaf,
        max_features=max_features,
        criterion=criterion,
       
        
        
    )

    model.fit(X_train, y_train)

    st.session_state.model = model

    st.sidebar.success("Model trained successfully!")

# Restore GridSearchCV optimized model
if st.sidebar.button("Use Best Saved Model"):
    st.session_state.model = best_model

# Chemical composition input
st.header("Enter Chemical Composition (wt%)")

input_data = {}

for feature in X_train.columns:

    input_data[feature] = st.number_input(
        feature,
        value=float(X_train[feature].median()),
        format="%.6f"
    )

new_data = pd.DataFrame([input_data])

# Prediction
if st.button("Predict Yield Strength"):

    prediction = st.session_state.model.predict(new_data)

    st.metric(
        "Predicted Yield Strength",
        f"{prediction[0]:.2f} MPa"
    )

# Display active hyperparameters
st.subheader("Current Model Hyperparameters")

params = st.session_state.model.get_params()

st.write({
    "n_estimators": params["n_estimators"],
    "max_depth": params["max_depth"],
    "max_features": params["max_features"],
    "min_samples_split": params["min_samples_split"],
    "min_samples_leaf": params["min_samples_leaf"],
    "bootstrap": params["bootstrap"]
})
