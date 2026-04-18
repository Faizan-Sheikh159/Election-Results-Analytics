import pandas as pd
import numpy as np

np.random.seed(42)

data = {
    "respondent_id": range(1, 201),
    "region": np.random.choice(["North", "South", "East", "West"], 200),
    "age_group": np.random.choice(["18-25", "26-35", "36-50"], 200),
    "option_selected": np.random.choice(["Option A", "Option B", "Option C"], 200)
}

df = pd.DataFrame(data)
df.to_csv("data/poll_data.csv", index=False)

print("Dataset created!")