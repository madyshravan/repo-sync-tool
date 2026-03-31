import os

repo_a = "D:/Sites/a_reader-app-ui/src/lib"
repo_b = "D:/Sites/b_preview-lite/src"
results_file = "sync_results.txt"

folders_to_check = ["v1", "v2", "v3", "v4"]

import os

repo_a = "D:/Sites/a_reader-app-ui/src/lib"
repo_b = "D:/Sites/b_preview-lite/src"

folders_to_check = ["v1", "v2", "v3", "v4"]

changed_count = 0
missing_count = 0

# 📝 open report file
with open("report.txt", "w", encoding="utf-8") as report:

    for folder in folders_to_check:
        report.write(f"\n📂 {folder}\n")

        path_a = os.path.join(repo_a, folder)
        path_b = os.path.join(repo_b, folder)

        for root, _, files in os.walk(path_a):
            for file in files:
                file_a = os.path.join(root, file)

                relative_path = os.path.relpath(file_a, path_a)
                file_b = os.path.join(path_b, relative_path)

                if os.path.exists(file_b):
                    with open(file_a, "r", encoding="utf-8") as f1, open(file_b, "r", encoding="utf-8") as f2:
                        if f1.read() != f2.read():
                            report.write(f"⚠️ Changed: {relative_path}\n")
                            changed_count += 1
                else:
                    report.write(f"❌ Missing: {relative_path}\n")
                    missing_count += 1

    # summary
    report.write("\n📊 Summary:\n")
    report.write(f"Changed: {changed_count}\n")
    report.write(f"Missing: {missing_count}\n")