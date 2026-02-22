from dataclasses import dataclass

import pandas as pd


@dataclass
class DataIngestionArtifact:
    df:pd.DataFrame