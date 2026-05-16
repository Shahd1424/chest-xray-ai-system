import json

def load_data():
    with open("data/reports.json", "r") as f:
        return json.load(f)


def retrieve(query):
    data = load_data()

    results = []
    for item in data:
        if query.lower() in item["report"].lower():
            results.append(item["report"])

    return results[:3]