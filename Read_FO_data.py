import csv

def Unpack(str_val:str):
    
    hold_data = []
    return_val = []
    hold_data = str_val.split("-")
    stock_name = hold_data[0][0:len(hold_data[0])-2:1]
    stock_date = hold_data[0][len(hold_data[0])-2::1]
    stock_year = hold_data[2][0:4:1]
    stock_date = stock_date + "-" + hold_data[1] + "-" + stock_year
    if hold_data[2][4:6:1] == "CE":
      stock_pe_ce = "CE"
    else:
      stock_pe_ce = "PE"    
    stock_price = hold_data[2][6::1]
    return_val.append(stock_name)
    return_val.append(stock_date)
    return_val.append(stock_pe_ce)
    return_val.append(stock_price)
    # print(f"in routine{stock_name}, {stock_date}, {stock_pe_ce}, {stock_price}")
    return return_val

data_ce = []
data_pe = []
temp = []
header = []
with open("C:\\Users\\VIRAL\\OneDrive\\Desktop\\Python_Program\\op140825.csv","r") as csv_file:
    csv_reader = csv.reader(csv_file)
    header = next(csv_reader)
    list_data = list(csv_reader)
    for i in range(0,len(list_data)):
       if "RELIANCE" in list_data[i][0]:
            temp = Unpack((list_data[i][0].removeprefix("OPTSTK")))
            if temp[0] == "RELIANCE" and "AUG" in temp[1]:
                    if temp[2] == "CE":
                        temp.append(list_data[i][8])
                        data_ce.append(temp) # + list(list_data[i][8]))
                    else:
                        temp.append(list_data[i][8])
                        data_pe.append(temp) # + list(list_data[i][8]))
                    temp = []
            
data_ce.sort(key=lambda x: int(round(float(x[4]),ndigits=0)),reverse=True)      
data_pe.sort(key=lambda x: int(round(float(x[4]),ndigits=0)),reverse=True)

header = []
header.insert(0,"Open Contracts")
header.insert(0,"Strike Price")
header.insert(0,"Put_call")
header.insert(0,"Contract Enddate")
header.insert(0,"Stock Name")

data_ce.insert(0,header)
data_pe.insert(0,header)

with open("data_ce_csv.csv","w") as csv_file:
    csv_writer = csv.writer(csv_file,lineterminator="\r")
    csv_writer.writerows(data_ce)
    csv_file.close

with open("data_pe_csv.csv","w") as csv_file:
    csv_writer = csv.writer(csv_file,lineterminator="\r")
    csv_writer.writerows(data_pe)
    csv_file.close