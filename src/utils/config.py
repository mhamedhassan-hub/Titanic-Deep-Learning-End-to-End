import os 
from dotenv import load_dotenv
import joblib
import tensorflow as tf


#load .env
load_dotenv(override=True)

#get the variable 
APP_NAME = os.getenv("APP_NAME")
VERSION = os.getenv("VERSION")
API_SECRET_KEY = os.getenv("API_SECRET_KEY")

#creat path models
SRC_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODELS_FOLDER_PATH = os.path.join(SRC_DIR, "artifacts")

# load models 
preprocessor = joblib.load(os.path.join(MODELS_FOLDER_PATH, "preprocessor.joblib"))
model  = tf.keras.models.load_models(os.path.join(MODELS_FOLDER_PATH, "best_model.keras"))