import os
from os.path import join, dirname
from dotenv import load_dotenv

dotenv_path = join(dirname(__file__), '.env')
load_dotenv()

def init():
    global poppler_path, tesseract_path, input_path, logs_path, base_path
    poppler_path = os.environ.get("POPPLER_PATH")
    tesseract_path = os.environ.get("TESSERACT_EXE")
    input_path = os.environ.get("INPUT_PATH")
    logs_path = os.environ.get("LOGS_PATH")
    base_path = os.environ.get("BASE_PATH")