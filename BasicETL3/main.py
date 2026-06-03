import json

def findChampion(data, metric):
    return max(
        data,
        key=lambda item: data[item][metric]
    )

with open("transactions.csv", 'r') as file:
    next(file)

    customersDict = {}
    categoriesDict = {}
    productsDict = {}
    for line in file:
        line = line.strip()
        line = line.split(',')

        customer = line[1]
        product = line[2]
        category = line[3]
        quantity = int(line[4])
        price = int(line[5])

        revenue = quantity*price

        if customer not in customersDict:
            customersDict[customer] = {
                "Orders": 0,
                "Revenue": 0
            }
        customersDict[customer]["Orders"] += 1
        customersDict[customer]["Revenue"] += revenue

        if category not in categoriesDict:
            categoriesDict[category] = {
                "Quantity": 0,
                "Revenue": 0
            }
        categoriesDict[category]["Quantity"] += quantity
        categoriesDict[category]["Revenue"] += revenue

        if product not in productsDict:
            productsDict[product] = {
                "Quantity": 0,
                "Revenue": 0
            }
        productsDict[product]["Quantity"] += quantity
        productsDict[product]["Revenue"] += revenue

    print(customersDict)

finalDict = {
    "Customers": customersDict,
    "Categories": categoriesDict,
    "Products": productsDict,
    "Reports": {
        "Champions": {}
    }
}

championCustomer = findChampion(customersDict, "Revenue")
finalDict["Reports"]["Champions"]["Customer"] = {championCustomer: customersDict[championCustomer]}

championCategory = findChampion(categoriesDict, "Revenue")
finalDict["Reports"]["Champions"]["Category"] = {championCategory: categoriesDict[championCategory]}

championProduct = findChampion(productsDict, "Quantity")
finalDict["Reports"]["Champions"]["Product"] = {championProduct: productsDict[championProduct]}

with open("transactions.json", 'w') as jsonFile:
    json.dump(finalDict, jsonFile, indent=4)
