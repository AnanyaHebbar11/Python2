from extract import read_data
import transform
import load

raw_data= read_data()

new_cd=transform.transform_data(raw_data)

status = load.insert_data(new_cd, "cleaned_us_customers_data")

print(status)

   

