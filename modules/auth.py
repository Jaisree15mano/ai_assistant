import pandas as pd
import os

TEACHER_FILE = "data/teachers.csv"
STUDENT_FILE = "data/students.csv"


# ---------------- LOGIN FUNCTION ---------------- #
def login_user(identifier, password, role):

    if role == "teacher":

        if not os.path.exists(TEACHER_FILE):
            return None

        df = pd.read_csv(TEACHER_FILE)

        # convert to string to avoid datatype problems
        df["email"] = df["email"].astype(str)
        df["password"] = df["password"].astype(str)

        user_row = df[(df["email"] == identifier) & (df["password"] == password)]

        if not user_row.empty:
            return {
                "name": user_row["name"].values[0],
                "email": user_row["email"].values[0]
            }

        return None


    elif role == "student":

        if not os.path.exists(STUDENT_FILE):
            return None

        df = pd.read_csv(STUDENT_FILE)

        df["reg_no"] = df["reg_no"].astype(str)

        user_row = df[df["reg_no"] == identifier]

        if not user_row.empty:

            correct_password = identifier[-4:]

            if password == correct_password:
                return {
                    "name": user_row["name"].values[0],
                    "reg_no": user_row["reg_no"].values[0]
                }

        return None


# ---------------- REGISTER TEACHER ---------------- #
def register_teacher(name,email,phone,subject,password):

    if not os.path.exists(TEACHER_FILE):
        pd.DataFrame(
            columns=["name","email","phone","subject","password"]
        ).to_csv(TEACHER_FILE,index=False)

    df = pd.read_csv(TEACHER_FILE)

    if email in df["email"].values:
        return False

    new_teacher = pd.DataFrame([{
        "name":name,
        "email":email,
        "phone":phone,
        "subject":subject,
        "password":password
    }])

    df = pd.concat([df,new_teacher], ignore_index=True)

    df.to_csv(TEACHER_FILE,index=False)

    return True


# ---------------- STUDENT LOGIN ---------------- #
def login_student(reg_no,password):

    if not os.path.exists(STUDENT_FILE):
        return None

    df = pd.read_csv(STUDENT_FILE)

    df["reg_no"] = df["reg_no"].astype(str)

    student = df[df["reg_no"] == reg_no]

    if student.empty:
        return None

    correct_password = reg_no[-4:]

    if password != correct_password:
        return None

    return student.iloc[0].to_dict()