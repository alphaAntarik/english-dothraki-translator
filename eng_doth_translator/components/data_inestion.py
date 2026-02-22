import sys
from eng_doth_translator.entity.config_entity import DataIngestionConfig

import pandas as pd
from sqlalchemy import create_engine,text

from eng_doth_translator.exception.exception import TranslatorException
class DataIngestion:
    def __init__(self, data_ingestion_config:DataIngestionConfig):
        self.data_ingestion_config = data_ingestion_config
        
    def load_table(self,tables,engine, table_name, chunksize=None, where=None, dtype=None):
        try:
            tbl = tables[table_name]
            query = f"SELECT * FROM `{tbl}`"
            if where:
                query += f" WHERE {where}"

            if chunksize:
                # chunked read → concatenate to one DataFrame
                chunks = pd.read_sql(query, engine, chunksize=chunksize)
                df = pd.concat(
                    (c.astype(dtype) if dtype else c for c in chunks),
                    ignore_index=True
                )
                return df
            else:
                df = pd.read_sql(query, engine)
                if dtype:
                    df = df.astype(dtype)
                return df
        except Exception as e:
          TranslatorException(e,sys)

    def initiate_data_ingestion(self):
        tables = {
            "eng_doth_table":      self.data_ingestion_config.trainingpipelineconfig.table_name,
        
        }

        engine = create_engine(self.data_ingestion_config.trainingpipelineconfig.sql_url, pool_pre_ping=True, pool_recycle=3600)
        df_eng_doth_table     = self.load_table(tables,engine, table_name= "eng_doth_table")
        return df_eng_doth_table
        

        
        
    