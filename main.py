import os
import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

from sampler import sample_frames
from detector import detect_person
from segment import build_segments
from cutter import cut_video
from config import INPUT_DIR, OUTPUT_DIR


def process_video(video_path):
    print(f"处理视频: {video_path}")

    temp_dir = "./temp_frames"
    os.makedirs(temp_dir, exist_ok=True)

    frames = sample_frames(video_path, temp_dir)

    timestamps = []
    for frame_path, t in frames:
        if detect_person(frame_path):
            timestamps.append(t)

    segments = build_segments(timestamps)

    print("检测片段:", segments)

    if segments:
        cut_video(video_path, segments, OUTPUT_DIR)

    for f in os.listdir(temp_dir):
        os.remove(os.path.join(temp_dir, f))


class Handler(FileSystemEventHandler):
    def on_created(self, event):
        if event.src_path.endswith(".mp4"):
            time.sleep(2)
            process_video(event.src_path)


if __name__ == "__main__":
    os.makedirs(INPUT_DIR, exist_ok=True)
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    observer = Observer()
    observer.schedule(Handler(), path=INPUT_DIR, recursive=False)
    observer.start()

    print("监听中...")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()

    observer.join()
