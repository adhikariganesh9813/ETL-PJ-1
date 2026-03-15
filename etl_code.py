import glob
import pandas as pd 
import xml.etree.ElementTree as ET 
from datetime import datetime

# final output files
log_file = "log_file.txt"
target_file = "transformed_data.csv"

# extract data from csv
def extract_from_csv(file_to_process):
    dataframe = pd.read_csv(file_to_process)
    return dataframe

# extract data from json
def extract_from_json(file_to_process):
    dataframe = pd.read_json(file_to_process, lines = True) #lines=True treats each line as a separate JSON object
    return dataframe    

# extract data from xml
def extract_from_xml(file_to_process):
    dataframe = pd.DataFrame(columns = ["name", "height", "weight"])
    tree = ET.parse(file_to_process)
    root = tree.getroot()
    for person in root:
        name = person.find("name").text
        height = float(person.find("height").text)
        weight = float(person.find("weight").text)
        dataframe = pd.concat([dataframe, pd.DataFrame([{"name":name, "height":height, "weight":weight}])], ignore_index= True)
    return dataframe

# collective extraction function using glob
def extract():
    extracted_data = pd.DataFrame(columns = ['name','height','weight']) # create an empty dataframe

    # process all csv file, except the target file
    for csvfile in glob.glob("*.csv"):
        if csvfile != target_file:
            extracted_data = pd.concat([extracted_data, pd.DataFrame(extract_from_csv(csvfile))], ignore_index = True)

    # process all json files
    for jsonfile in glob.glob("*.json"):
        extracted_data = pd.concat([extracted_data, pd.DataFrame(extract_from_json(jsonfile))], ignore_index = True)

    # process all xml files
    for xmlfile in glob.glob("*.xml"):
        extracted_data = pd.concat([extracted_data, pd.DataFrame(extract_from_xml(xmlfile))], ignore_index = True)

    return extracted_data

''' The extracted data has height in inches and weight in pounds, but the application
    requires height in meters and weight in kilograms, rounded to two decimal places'''

# transformation

def transform(data):
    # inches to meters, 1 inch = 0.0254 m, round off to two decimal places
    data['height'] = round(data.height * 0.0254, 2)

    # pounds to kg, 1 pound = 0.45359237 kgs, round off to two decimal places
    data['weight'] = round(data.weight * 0.45359237, 2)

    return data

# load data

def load_data(target_file, transformed_data):
    transformed_data.to_csv(target_file)

# logging

def log_progress(message):
    timestamp_format = '%Y-%m-%d-%H:%M:%S' # Year-Month-Day-Hour-Minute-Second 
    now = datetime.now() # current timestamp
    timestamp = now.strftime(timestamp_format) 
    with open(log_file,"a") as f: 
        f.write(timestamp + ',' + message + '\n') 
        
# Testing

# Log the init of the ETL
log_progress("ETL Started") 
 
# Log the beginning of the Extraction 
log_progress("Extraction Started") 
extracted_data = extract() 
 
# Log the completion of the Extraction
log_progress("Extraction Ended") 
 
# Log the beginning of the Transformation 
log_progress("Transformtion Started") 
transformed_data = transform(extracted_data) 
print("Success! Transformed Data") 
print(transformed_data) 
 
# Log the completion of the Transformation
log_progress("Transformtion Ended") 
 
# Log the beginning of the Loading
log_progress("Loading Started") 
load_data(target_file,transformed_data) 
 
# Log the completion of the Loading process 
log_progress("Loading Ended") 
 
# Log the completion of the ETL process 
log_progress("ETL Success!") 
