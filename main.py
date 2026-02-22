
from eng_doth_translator.components.data_inestion import DataIngestion
from eng_doth_translator.logging.logger import logging
from eng_doth_translator.entity.config_entity import DataIngestionConfig, TrainingPipelineConfig

if __name__ == "__main__":
    training_pipeline_config=TrainingPipelineConfig()
    logging.info('initiating data ingestion')
    data_ingestion_config=DataIngestionConfig(trainingpipelineconfig=training_pipeline_config)
    data_ingestion=DataIngestion(data_ingestion_config =data_ingestion_config)
    dataingestionartifact=data_ingestion.initiate_data_ingestion()
    logging.info('data ingestion completed')
    logging.info('initiating data transformation')
    