import cbsodata
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import numpy as np
import textwrap


#  1. Fetching data
# CBS table 85366ENG: Labor participation; position in the household
# Source: https://opendata.cbs.nl/#/CBS/en/dataset/85366ENG/table?ts=1774703557855

df = pd.DataFrame(cbsodata.get_data("85366ENG"))
print("Finished fetching data from CBS API")


#  2. Filtering data
df_quarterly = df[df["Periods"].str.contains("qua")] #filtering by the quarterly periods
df_2025      = df_quarterly[df_quarterly["Periods"].str.contains("2025")] #filtering by the quarters of 2025
df_filtered  = df_2025[df_2025["Age"] == "15 to 74 years"] #filtering on the largest age category
df_sex       = df_filtered[df_filtered["Sex"].isin(["Male", "Female"])] #filtering by each sex
df_hp        = df_sex[df_sex["PositionInHousehold"].isin([
                   "Single person",
                   "Partner in couple without child(ren)",
                   "Partner in couple with child(ren)",
                   "Parent in single-parent household" ])] #filtering by relevant household position

df_grouped = df_hp.groupby(["Sex", "PositionInHousehold"])["NetLabourParticipationRate_24"].mean().reset_index() #grouping to make it tabulation ready

# 3. Definition of categories
positions = df_grouped["PositionInHousehold"].unique()
male_values = df_grouped[df_grouped["Sex"] == "Male"]["NetLabourParticipationRate_24"].values
female_values = df_grouped[df_grouped["Sex"] == "Female"]["NetLabourParticipationRate_24"].values

# 4. Figure creation
fig, ax = plt.subplots(figsize=(10, 6))

# 5. Drawing the bars
x = np.arange(len(positions))
width = 0.35
bars_male = ax.bar(x - width/2, male_values, width, label="Male", color="#2166ac")
bars_female = ax.bar(x + width/2, female_values, width, label="Female", color="#d6604d")

# 6. Formatting
ax.set_xlabel("Household Position")
ax.set_ylabel("Net Labour Participation Rate (%)")
ax.set_ylim(50, 100)
ax.bar_label(bars_male, fmt="%.1f", padding=3)
ax.bar_label(bars_female, fmt="%.1f", padding=3)
ax.set_title("Labour Participation by Household Position in the Netherlands, 2025")
ax.set_xticks(x)
ax.set_xticklabels(positions)
ax.set_xticklabels(positions, rotation=15, ha="right")
ax.legend()
wrapped_positions = [textwrap.fill(label, width=15) for label in positions]
ax.set_xticklabels(wrapped_positions, rotation=0, ha="center")

# 7. Showing the graph
plt.tight_layout()
plt.savefig("labour_participation_2025.png", dpi=150, bbox_inches="tight")
plt.show()
