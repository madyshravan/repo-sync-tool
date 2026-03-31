from plyer import notification
import os
import time

from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

repo_a = "D:/Sites/a_reader-app-ui/src/lib"
repo_b = "D:/Sites/b_preview-lite/src"

folders_to_check = ["v1", "v2", "v3", "v4"]

def run_comparison():
    changed_count = 0
    missing_count = 0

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

        report.write("\n📊 Summary:\n")
        report.write(f"Changed: {changed_count}\n")
        report.write(f"Missing: {missing_count}\n")

    print("✅ Report updated")
    if changed_count > 0 or missing_count > 0:
        notification.notify(
        title="🚨 Repo Out of Sync",
        message=f"{changed_count} changed, {missing_count} missing",
        timeout=5
    )

# ✅ Watcher handler
last_run = 0

class MyHandler(FileSystemEventHandler):
    def on_modified(self, event):
        global last_run

        if time.time() - last_run < 2:
            return

        last_run = time.time()

        print("🔄 Change detected")
        run_comparison()



# ✅ Start watcher
observer = Observer()
observer.schedule(MyHandler(), path=repo_a, recursive=True)

observer.start()

print("👀 Watching for changes...")

try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    observer.stop()

observer.join()