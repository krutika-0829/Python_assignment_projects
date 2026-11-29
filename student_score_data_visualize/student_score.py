import requests
import pandas as pd
import matplotlib.pyplot as plt
from dotenv import load_dotenv
import logging 
import os

load_dotenv()

URL = os.getenv("API_URL")
if not URL:
    raise ValueError("API_URL is not set in .env")

logging.basicConfig(
    filename="data_visualization.log",
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


def fetch_data():
    try:
        response = requests.get(
            URL,
            params={"_expand": ["student", "assessment"], "_limit": 200},
            timeout=10,
        )
        response.raise_for_status()
        data = response.json()
        return data
    except requests.exceptions.RequestException :
        logger.exception("Error fetching data")
        return []



# Original data consists of several columns, for simplicity(given the task) i just kept student_id,score and assesment.type.
def process_data(raw_data):
    
    df = pd.json_normalize(raw_data)

    # to view original_data
    # print(df.head())
    # print(df.info())

    df = df[["student_id","score","assessment.type"]]

    df = df.rename(columns={"assessment.type": "type"})

    df = df.dropna()

    df = df[(df["score"] >= 0) & (df["score"] <= 100)]

    logger.info("Rows after cleaning: %d", len(df))
    return df 

def calculate_average(df):
    overall_avg = df["score"].mean()
    avg_by_type = df.groupby("type")["score"].mean()
    return overall_avg,avg_by_type

def plot_chart(avg_by_type, overall_avg):
    """Draw and save the bar chart."""

    bars = plt.bar(
        avg_by_type.index,
        avg_by_type.values,
        color=["pink", "violet", "yellow"],
    )
    plt.bar_label(bars, fmt="%.1f")  # fmt controls how the number on top of each bar is shown
    plt.axhline(
        overall_avg, 
        color="red", 
        linestyle="--",
        label=f"Overall avg: {overall_avg:.1f}"
    )
    plt.title("Average Student Score by Assessment Type")
    plt.xlabel("Assessment Type")
    plt.ylabel("Average Score")
    plt.legend()
    plt.tight_layout()                #fixes the spacing 
    plt.savefig("average_scores.png")  #saves chart
    plt.show()



def main():
    raw_data = fetch_data()
    if not raw_data:
        print("No data fetched.")
        return
    df = process_data(raw_data)
    overall_avg, avg_by_type = calculate_average(df)

    print("Overall average score:", round(overall_avg, 2))
    print(avg_by_type)

    plot_chart(avg_by_type, overall_avg)


if __name__ == "__main__":
    main()

















