# WAP to generate multiplication table from 2 to 20 and write it to the different files. place these files in a foler for a 13 year old

def generateTable(n):
    table = ""
    for i in range(1, 11):
        table += f"{n} * {i} = {n*i}\n"

    with open(f"tables/table_{n}.txt","w") as f:
        f.write(table)