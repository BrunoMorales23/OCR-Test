from settings import *
from log import *
from tesseract import *
import os

current_log_path = logs.setTodayLogName(settings.base_path, settings.logs_path)
logs.createLog(current_log_path)
inputs = os.listdir(settings.input_path)


for input in inputs:
    if input.endswith(".pdf"):
        current_input_path = settings.input_path.replace("./", "")+input
        current_input_path = join(dirname(__file__), current_input_path).replace("\\", "/")
        ocr_content = tesseract.pdfToText(settings.tesseract_path, settings.poppler_path, current_input_path)
        logs.writeLog(current_log_path, ocr_content)