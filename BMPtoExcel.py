import pandas as pd
from io import StringIO
from openpyxl import load_workbook
from openpyxl.cell.cell import MergedCell
from openpyxl.utils import get_column_letter, column_index_from_string

wb = load_workbook("template.xlsx")
ws = wb["Template"]
with open("[ENTER DOC NAME HERE]", "r") as f:
    data = f.read()

print(type(data))
def next_column(column, steps):
    return get_column_letter(column_index_from_string(column) + steps)
Headers =[]

for cell in ws[1]:
  if cell.value is not None:
    Headers.append([cell.column_letter, cell.value])

print(Headers)
frequencyStrgs = data.split("Frequency Keys")[1].split("Duration Keys")[0]
durationStrgs = data.split("Duration Keys")[1].split("EVENT RECORDING START")[0]
eventStrgs = data.split("EVENT RECORDING START")[1]
df = pd.read_csv(
    StringIO(eventStrgs),
    header = None,
    names = ["type","key","event","time"]
)

#ok. so now we have hit a wall.w e hae the data and now its time to anipulate the data.
#a few problems to be solved:

#(1) SR vs EO.
#There is duration for SR. For Faith's output, we want frequencies that occured in EO and SR to be in different columns. So well need some way to detect that efficently.
#(2) KSF Variation - There is a ton of overlap in KSF stuff but.. also there is.. stuff that is different.
#If we want to make this tool so that we can have easily accessible within session graphs.. we need to be curious about ways that the KSF can variate between things.
#(3) New Dataframe Outputs
#Uh.. yeah. got to output in a pattern.
#(4) User input?
#User input is two problems sort of. Input and output. How do we let users input files that they want, and how do we account for different outputs that users might want?
#(5) Ask people what would be helpful. Don't just try to do everything solo.


def HeaderSearch(EventVar):
   for x in Headers:
    if x[1] == "Problem Behavior: [Describe]":
      ws[f"{x[0]}1"] = EventVar
      x[1] = EventVar

      return x[0]

def FreqValues(EventVar,ColLet1,ColLet2):
    excelrow1 = 4
    excelrow2 = 4
    ndf = df[df["event"] == EventVar]["time"]
    print(ndf)
    #loop through ndf.. maybe an easier way. Will want to ask time at each poitn, and then be like.. does thi time exist in EO or in
    for i in ndf:


      if SRtf(i):
      #this means SR phase is true, so we want ColLet2
        ws[f"{ColLet2}{excelrow2}"] = i
        excelrow2 += 2
      else:

        ws[f"{ColLet1}{excelrow1}"] = i
        excelrow1 += 2

freqdf = df[df["type"] == "Freq"]
print(freqdf)
for i in freqdf["event"].unique():
  let = HeaderSearch(i)
  print(let)
  FreqValues(i,next_column(let,1),next_column(let,2))
dur_df = df[df["type"] == "Dur"]
freq_df = df[df["type"] == "Freq"]
sr_df = df[df["event"] == "SR+"]
sessionend = df.loc[df["type"] == "End", "time"].iloc[0]
print(sessionend)
#so i'm just like. how do we think about.. obviously, interve
ws["J4"] = 0
excel_row = 4
def DurValues(EventVar):
  excel_row = 4
  ndf = df[df["event"] == EventVar]
  values = []
  for i in range(0, len(ndf), 2):
    values = ndf["time"].iloc[i:i+2].tolist()
    #SR+
    ws[f"C{excel_row}"] = values[0]
    ws[f"C{excel_row + 1}"] = values[1]
    #EO

    ws[f"J{excel_row + 1}"] = values[0]
    if values[1] != sessionend:
      ws[f"J{excel_row + 3}"] = values[1]

    excel_row += 3
    print(values)
  return values[1]
if DurValues("SR+") != sessionend:
  ws[f"J{excel_row + 3}"] = sessionend

#thinking maybe we just.. make it so that every frequency value is like.. added but just in order of occurance I guess? if that makes sense.
wb.save("output.xlsx")
#ok smart programmer time. we have one set of intervals SR+. Either True or False.
#function for SR+? true false?


