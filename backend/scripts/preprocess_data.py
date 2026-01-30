import pandas as pd
from sklearn.preprocessing import MinMaxScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
import joblib

def preprocess_data(file_path):
    df = pd.read_csv(file_path)
    # Handle infinities and NaNs
    df.replace([float('inf'), -float('inf')], pd.NA, inplace=True)
    df.dropna(inplace=True)
    
    # Separate features and target
    X = df.drop('Label', axis=1)
    y = df['Label']
    
    # Identify categorical and numerical features
    categorical_features = X.select_dtypes(include=['object']).columns
    numerical_features = X.select_dtypes(exclude=['object']).columns
    
    # Create preprocessing pipeline
    preprocessor = ColumnTransformer(
        transformers=[
            ('num', MinMaxScaler(), numerical_features),
            ('cat', OneHotEncoder(handle_unknown='ignore'), categorical_features)
        ])
        
    X_processed = preprocessor.fit_transform(X)
    
    # Save the preprocessor
    joblib.dump(preprocessor, 'models/preprocessor.joblib')
    
    return pd.DataFrame(X_processed, columns=preprocessor.get_feature_names_out()), y

if __name__ == '__main__':
    # Use your CICIDS file path
    X_processed, y = preprocess_data('path/to/CICIDS2017.csv')
    print("Preprocessing complete. Data shape:", X_processed.shape)
