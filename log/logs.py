from os.path import join, dirname
import datetime

def setTodayLogName(base_path, logs_path):
    today_date = datetime.datetime.now()
    log_final_path = logs_path + str(today_date.month) + " " + str(today_date.day) + ".txt"
    output_path = join(dirname(base_path), log_final_path).replace("./", "")
    return output_path

def createLog(log_path):
    try:
        with open(log_path, "x") as f:
            print("Log creado")
    except FileExistsError:
            print("Log ya existente")
            pass
    except Exception as e:
         print(f"No fue posible crear el log. Excepción: {e}")

def writeLog(log_path, log_content):
    try:
        with open(log_path, "a", encoding="utf-8") as f:
            f.write(log_content)
    except Exception as e:
        print(f"No fue posible escribir valores dentro del log. Excepción: {e}")