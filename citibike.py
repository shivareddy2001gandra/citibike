import requests
import os 
import json 
from datetime import datetime,timezone,date
volume_path = "/Volumes/citibke_cat/citibike_raw_scma/citibike_vlm"
def fetch_citibike():
    url  = "https://gbfs.citibikenyc.com/gbfs/en/station_status.json"
    response = requests.get(url)
    py_dict1 = response.json()
    return py_dict1
def write_citibike():
    py_dict = fetch_citibike()
    dt = datetime.now(timezone.utc)
    tmp_date= dt.strftime("%Y-%m-%dT%H-%M-%SZ")
    print(tmp_date)
    #tmp_date = str(datetime.now(timezone.utc))
    #tmp_date = tmp_date.split('.')[0].replace(" ","T")+("Z")
    #filename = f"station_status_{tmp_date}.json"
    #file_path = os.path.join(volume_path,filename)
    #with open(file_path,"w") as f:
        #json.dump(py_dict,f)
write_citibike()
