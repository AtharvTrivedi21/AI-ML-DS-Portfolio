import os
import json
import random
import shutil
from datetime import datetime

BASE_DIR = os.getcwd()
INCOMING = os.path.join(BASE_DIR, "incoming")

CATEGORIES = {
    "Computer-Vision": ["cv2", "opencv", "image", "cnn"],
    "NLP": ["nlp", "bert", "tokenizer", "text"],
    "Deep-Learning": ["tensorflow", "torch", "lstm", "transformer"],
    "Machine-Learning": ["sklearn", "regression", "classification"],
    "Data-Analysis": ["pandas", "matplotlib", "seaborn"]
}

def classify_notebook(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            nb = json.load(f)

        text = ""
        for cell in nb.get("cells", []):
            if cell.get("cell_type") == "code":
                text += "".join(cell.get("source", [])).lower()

        for category, keywords in CATEGORIES.items():
            for kw in keywords:
                if kw in text:
                    return category

    except:
        pass

    return "Machine-Learning"


def generate_commit_message(filename, category):
    name = filename.replace(".ipynb", "").replace("_", " ")
    return f"Added {name} notebook to {category}"


def main():
    files = [f for f in os.listdir(INCOMING) if f.endswith(".ipynb")]

    if not files:
        print("No files to process")
        return

    num_files = random.randint(1, min(2, len(files)))
    selected = random.sample(files, num_files)

    for file in selected:
        src = os.path.join(INCOMING, file)
        category = classify_notebook(src)

        dest_dir = os.path.join(BASE_DIR, category)
        os.makedirs(dest_dir, exist_ok=True)

        dest = os.path.join(dest_dir, file)
        shutil.move(src, dest)

        msg = generate_commit_message(file, category)

        os.system(f'git config user.name "github-actions"')
        os.system(f'git config user.email "actions@github.com"')
        os.system(f'git add "{dest}"')
        os.system(f'git commit -m "{msg}"')

    os.system("git push")


if __name__ == "__main__":
    main()