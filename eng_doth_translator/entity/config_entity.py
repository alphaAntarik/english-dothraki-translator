from datetime import datetime

from eng_doth_translator.constants import training_pipeline
from eng_doth_translator.entity.artifacts import DataIngestionArtifact


class TrainingPipelineConfig:
    def __init__(self,timestamp=datetime.now()):
        timestamp=timestamp.strftime("%m_%d_%Y_%H_%M_%S")
        self.pipeline_name=training_pipeline.PIPELINE_NAME
        self.artifact_name=training_pipeline.ARTIFACT_DIR
        self.check_point_path=training_pipeline.CHECKPOINT_PATH
        self.sql_url =training_pipeline.SQL_URL
        self.table_name =training_pipeline.TABLE_NAME
        self.model_ckpt =training_pipeline.MODEL_CKPT
       
        
     

      
        self.timestamp: str=timestamp
        
class DataIngestionConfig:
    def __init__(self, trainingpipelineconfig:TrainingPipelineConfig):
        self.trainingpipelineconfig = trainingpipelineconfig
        
class DataTransformationConfig:
    def __init__(self, data_ingestion_artifact:DataIngestionArtifact,trainingpipelineconfig:TrainingPipelineConfig):
        self.data_ingestion_artifact = data_ingestion_artifact
        self.trainingpipelineconfig=trainingpipelineconfig
        
 