#W2 - Text File Handling Intro Demo

#STEP 1: Import the csv library
import csv

total_records = 0

#STEP 2: Connect to file
#--connected to file---------------
#Include relative file path in open() - make sure to switch \ to /
with open("simple.csv") as csvfile:
    #Make sure to indent inside of code block
    
    #allow the csv reader to indent inside and read the file
    file = csv.reader(csvfile)
    #File = entire data from file! Organized as records

    #STEP 3: Process through every record (row) in the file
    for record in file:
        #add +1 to total_records to keep accurate count
        total_records += 1 #total_records = total_records + 1

        #print(record)  #entire record/row data as a list

        name = record[0] #name field
        number = record[1] #number field
        color = record[2] #color field

        print(f"{name}'s number is {number} and they love the color {color}!")

#--Disconnected from file----------------
print("------------------------------")
print(f"\nTOTAL RECORDS: {total_records}\n")