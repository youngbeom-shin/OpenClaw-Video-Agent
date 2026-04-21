import os
import subprocess

def cut_video(video_path, segments, output_dir):
    base = os.path.basename(video_path).split(".")[0]

    for i, (start, end) in enumerate(segments):
        output_file = os.path.join(output_dir, f"{base}_clip_{i}.mp4")

        cmd = [
            "ffmpeg",
            "-i", video_path,
            "-ss", str(start),
            "-to", str(end),
            "-c", "copy",
            output_file
        ]

        subprocess.run(cmd)
