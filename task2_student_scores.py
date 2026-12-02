
import urllib.request
import json
from pathlib import Path

# API endpoint
API_URL = "http://localhost:8000/api/scores"

# Fetch student scores
def fetch_scores():
    with urllib.request.urlopen(API_URL, timeout=10) as response:
        data = json.loads(response.read().decode("utf-8"))

    return data


# Calculate average score
def calculate_average(students):
    total = sum(student["score"] for student in students)
    average = total / len(students)
    return average


# Generate a simple bar chart as SVG
def create_chart(students, average):
    output_folder = Path(__file__).resolve().parent / "outputs"
    output_folder.mkdir(exist_ok=True)

    chart_path = output_folder / "student_scores_chart.svg"

    width = 650
    height = 400
    chart_bottom = 300
    chart_height = 220

    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}">',
        '<rect width="100%" height="100%" fill="white"/>',
        '<text x="325" y="30" text-anchor="middle" font-size="22">Student Scores</text>'
    ]

    for index, student in enumerate(students):
        name = student["name"]
        score = student["score"]

        bar_height = score / 100 * chart_height
        x = 60 + index * 115
        y = chart_bottom - bar_height

        svg.append(
            f'<rect x="{x}" y="{y}" width="65" height="{bar_height}" fill="steelblue"/>'
        )

        svg.append(
            f'<text x="{x + 32}" y="{y - 8}" text-anchor="middle">{score}</text>'
        )

        svg.append(
            f'<text x="{x + 32}" y="325" text-anchor="middle">{name}</text>'
        )

    svg.append(
        f'<text x="325" y="370" text-anchor="middle" font-size="16">Average: {average:.2f}</text>'
    )

    svg.append("</svg>")

    chart_path.write_text("\n".join(svg), encoding="utf-8")

    print("Chart saved at:", chart_path)


def main():
    try:
        students = fetch_scores()

        if not students:
            print("No student records found.")
            return

        print("Student scores fetched successfully!")

        for student in students:
            print(student["name"], ":", student["score"])

        average = calculate_average(students)

        print("\nAverage student score:", round(average, 2))

        create_chart(students, average)

    except Exception as error:
        print("Error:", error)


if __name__ == "__main__":
    main()
