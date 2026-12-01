
import pandas as pd 
from sklearn.pipeline import Pipeline 
from sklearn.base import BaseEstimator, TransformerMixin


from src.config import GLUCOSE_S1, ACETATE_S1, ACETATE_S2



class FeatureEngineer(BaseEstimator, TransformerMixin):

    def fit(self, X: pd.DataFrame, y=None): 
        return self 

    def transform(self, X: pd.DataFrame, y=None): 
        """DESCRIPTION: This function takes
        input DATAFRAME as X to apply custom transformation
        on features"""

def BuildPreprocessor() -> Pipeline: 

"""Consider adding a function to transform features into numpy arrays
and make data linear with a logarithmic transformation"""