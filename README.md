# Labor Participation by Household Position and Gender

## Summary
From the data available on the CBS portal, the Labor participation rate according to 
position in the household stood out the most. A visualization was created to ask the 
question 'How does household position affect labour participation, and does it affect 
men and women differently?' From the data for the most recent complete year, 2025, 
the findings show that across all positions of Single person, Parent in single-parent 
household, Partner in couple with child(ren), and Partner in couple without child(ren), 
there is a steady gender gap in net labour participation rate of around 10%. The 
disparity is greatest between single mothers and fathers sitting at 12 percentage points. 
Given that commonly there are more single mothers than fathers, this could benefit from 
further exploration. Additionally, the highest net labour rates for both genders is for 
parents in couples with children. This is contrary to prevailing notions that having 
children makes parents work less; it could be explained through couples responding to 
increased financial pressure due to increasing costs of living, but this also requires 
further study.

## Installation
```
pip install pandas numpy matplotlib cbsodata
```

## Usage

Run the following command in your terminal:
```
python main.py
```

## Data Source

The dataset *Labour Participation; Position in the Household* was accessed on 
2026-03-30 from the CBS open data portal:
https://opendata.cbs.nl/#/CBS/en/dataset/85366ENG/table

The package `cbsodata` fetches the data automatically with no manual download needed.