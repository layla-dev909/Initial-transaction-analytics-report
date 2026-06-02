import json

with open("transactions.csv", 'r') as file:
    next(file)

    customersDict = {}
    catagoriesDict = {}
    for line in file:
        line = line.strip()
        line = line.split(',')

        transaction_id = line[0]
        customer = line[1]
        product = line[2]
        category = line[3]
        quantity = int(line[4])
        price = int(line[5])

        revenue = quantity*price

        if customer not in customersDict:
            customersDict[customer] = {}
            customersDict[customer]["Orders"] = 0
            customersDict[customer]["Revenue"] = 0
        customersDict[customer]["Orders"] += 1
        customersDict[customer]["Revenue"] += revenue

        if category not in catagoriesDict:
            catagoriesDict[category] = {}
            catagoriesDict[category]["Quantity"] = 0
            catagoriesDict[category]["Revenue"] = 0
        catagoriesDict[category]["Quantity"] += quantity
        catagoriesDict[category]["Revenue"] += revenue

    print(customersDict)

finalDict = {
    "Customers": customersDict,
    "Categories": catagoriesDict
}

with open("transations.json", 'w') as jsonFile:
    json.dump(finalDict, jsonFile, indent=4)