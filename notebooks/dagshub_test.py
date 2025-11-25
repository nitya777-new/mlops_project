import mlflow
import dagshub

mlflow.set_tracking_uri("https://dagshub.com/nitya777-new/mlops_project.mlflow")
dagshub.init(repo_owner='nitya777-new', repo_name='mlops_project', mlflow=True)

import mlflow
with mlflow.start_run():
  mlflow.log_param('parameter name', 'value')
  mlflow.log_metric('metric name', 1)