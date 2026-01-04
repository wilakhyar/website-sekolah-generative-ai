import json
import os

SUBJECTS_FILE = "subjects.json"
PPT_FOLDER = "assets/ppt"

def load_subjects():
    if not os.path.exists(SUBJECTS_FILE):
        return []
    with open(SUBJECTS_FILE, "r") as f:
        return json.load(f)

def save_subjects(data):
    with open(SUBJECTS_FILE, "w") as f:
        json.dump(data, f, indent=2)

def get_subjects(user):
    data = load_subjects()

    if user["role"] == "admin":
        return data

    return [s for s in data if s["kelas"] == user["kelas"]]

def add_subject(nama, deskripsi, guru, kelas, ppt_file=None):
    subjects = load_subjects()

    ppt_path = None
    if ppt_file:
        os.makedirs(PPT_FOLDER, exist_ok=True)
        ppt_path = os.path.join(PPT_FOLDER, ppt_file.name)
        with open(ppt_path, "wb") as f:
            f.write(ppt_file.getbuffer())

    subjects.append({
        "nama": nama,
        "guru": guru,
        "deskripsi": deskripsi,
        "kelas": kelas,
        "ppt": ppt_path
    })

    save_subjects(subjects)
