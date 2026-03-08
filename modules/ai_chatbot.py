import pandas as pd

def teacher_ai_answer(question):

    try:
        df = pd.read_csv("data/students.csv")
    except:
        return "No student data available."

    # Convert columns to numeric
    df["marks"] = pd.to_numeric(df["marks"], errors="coerce")
    df["attendance"] = pd.to_numeric(df["attendance"], errors="coerce")

    question = question.lower()

    if "weak" in question or "low marks" in question:

        weak = df[df["marks"] < 40]

        if weak.empty:
            return "No weak students found."

        names = weak["name"].tolist()
        return "Weak students: " + ", ".join(names)

    elif "attendance" in question:

        low = df[df["attendance"] < 60]

        if low.empty:
            return "All students have good attendance."

        names = low["name"].tolist()
        return "Low attendance students: " + ", ".join(names)

    elif "highest" in question:

        top = df.loc[df["marks"].idxmax()]
        return f"Top student is {top['name']} with {int(top['marks'])} marks."

    elif "department" in question:

        dept = df.groupby("department")["marks"].mean()
        best = dept.idxmax()
        return f"{best} department has highest average marks."

    else:
        return "Try asking about weak students, attendance, highest marks, or department performance."