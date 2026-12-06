import pandas as pd

data = {
    "Name": [
        "Mahesh",
        "Ravi",
        "Mahesh",
        " Priya ",
        None,
        "Anil"
    ],
    "Age": [21, 22, 21, 20, None, 23],
    "City": [
        "Ballari",
        "Bengaluru",
        "Ballari",
        " Hyderabad ",
        None,
        "Mysuru"
    ]
}

df = pd.DataFrame(data)

df.to_excel("sample.xlsx", index=False)

print("Sample Excel file created successfully!")