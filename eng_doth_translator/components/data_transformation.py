import sys
from eng_doth_translator.entity.config_entity import DataTransformationConfig
from sklearn.model_selection import train_test_split
from eng_doth_translator.exception.exception import TranslatorException
from datasets import Dataset,DatasetDict
from transformers import AutoTokenizer


class DataTransformation:
    def __init__(self, data_transformation_config:DataTransformationConfig):
        self.data_transformation_config = data_transformation_config
    def train_test_val_split(self,df):
        try:
            train,test=train_test_split(df,test_size=0.3,random_state=42)
            test,val=train_test_split(test,test_size=1/3,random_state=42)
            return train,test,val 
        except Exception as e:
          TranslatorException(e,sys)
          
    def converting_into_dataset(self, train,test,val):
        try:
          dataset=DatasetDict(
            {
                'train':Dataset.from_pandas(train,preserve_index=False),
                'test':Dataset.from_pandas(test,preserve_index=False),
                'val':Dataset.from_pandas(val,preserve_index=False),
                
                
                
                }
            )
          
          return dataset
        except Exception as e:
          TranslatorException(e,sys)
          
          
    def data_tokenization(self,dataset):
        try:
          print(x)
        except Exception as e:
          TranslatorException(e,sys)
        

    def initiate_data_transformation(self):
        try:
            df=self.data_transformation_config.data_ingestion_artifact.df
            df.drop(['id'],axis=1,inplace=True)
            train,test,val=self,train_test_split(df)
            dataset=self.converting_into_dataset(train,test,val)
            
        except Exception as e:
          TranslatorException(e,sys)
        
        
