import pandas as pd
import joblib
import numpy as np

class TriageModel:
    def __init__(self, model_path="saved_model.pkl"):
        self.model = joblib.load(model_path)
        self.model_columns = self.model.feature_names_in_

    def preprocess(self, input_data: dict):
        """
        Convert input dictionary into model-ready dataframe
        """

        df = pd.DataFrame([input_data])

        # One-hot encode categorical columns
        df = pd.get_dummies(df)

        # Ensure all model columns exist
        for col in self.model_columns:
            if col not in df.columns:
                df[col] = 0

        # Keep column order same as training
        df = df[self.model_columns]

        return df

    def predict(self, input_data: dict):
        """
        Returns prediction, confidence, and explanation
        """

        processed_data = self.preprocess(input_data)

        prediction = self.model.predict(processed_data)[0]
        probabilities = self.model.predict_proba(processed_data)[0]
        confidence = float(np.max(probabilities))

        explanation = self.get_feature_importance(processed_data)

        return {
            "risk_level": int(prediction),
            "confidence": round(confidence * 100, 2),
            "explanation": explanation
        }

    def get_feature_importance(self, processed_data):
        """
        Returns top contributing features
        """

        if hasattr(self.model, "feature_importances_"):
            importances = self.model.feature_importances_

            feature_dict = dict(zip(self.model_columns, importances))

            # Sort by importance
            sorted_features = sorted(
                feature_dict.items(),
                key=lambda x: x[1],
                reverse=True
            )

            # Return top 5 important features
            top_features = sorted_features[:5]

            explanation = []
            for feature, importance in top_features:
                if processed_data.iloc[0][feature] > 0:
                    explanation.append({
                        "feature": feature,
                        "importance": round(float(importance), 4)
                    })

            return explanation

        return []
