import cv2, numpy as np, subprocess, os

def frames_to_mp4(frames, output_path, fps=12):
    tmp="/tmp/frames_wan"
    os.makedirs(tmp,exist_ok=True)
    for i,f in enumerate(frames):
        f.save(f"{tmp}/{i:06d}.png")
    subprocess.run([
        "ffmpeg","-y","-hwaccel","cuda",
        "-framerate",str(fps),
        "-i",f"{tmp}/%06d.png",
        "-c:v","h264_nvenc","-preset","fast",
        output_path
    ],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    for f in os.listdir(tmp): os.remove(f"{tmp}/{f}")
    os.rmdir(tmp)
    return output_path
