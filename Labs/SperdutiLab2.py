#W2 In Class Lab
#PROGRAM PROMPT:

#VARIABLE DICTIONARY:


#--IMPORTS----------------------------------
import csv
#--FUNCTIONS--------------------------------

#--MAIN EXECUTING CODE-----------------------

#initialize known or need values (counting variables!)
total_records = 0   #total records in file

with open("filehandling.csv") as csvfile:
    #read text file data into 'file'
    file = csv.reader(csvfile)
    #process each 'record' in 'file' (for loop!)
    for record in file:
        total_records += 1 #total_records = total_records + 1

        print(f"{}      {}     {}     {}")

print(f"\n\nNumber Of Computers: {total_records}")