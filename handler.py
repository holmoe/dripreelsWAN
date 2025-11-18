import runpod, uuid, os, requests
from image_utils import load_image_from_url
from wan_pipeline import run_i2v, run_f2f
from video_utils import frames_to_mp4
from backblaze import upload_to_b2

B2_BUCKET=os.getenv("B2_BUCKET")
B2_KEY=os.getenv("B2_KEY")
B2_SECRET=os.getenv("B2_SECRET")

def handler(event):
    data=event.get("input",{})
    job=str(uuid.uuid4())
    mode=data.get("mode","i2v")
    prompt=data.get("prompt","")
    fps=int(data.get("fps",12))
    duration=int(data.get("duration",3))
    callback=data.get("callback")

    try:
        if mode=="i2v":
            img=load_image_from_url(data["image_url"])
            frames=run_i2v(img,prompt,fps,duration)
        else:
            f=data["frames"]
            frames=run_f2f(load_image_from_url(f[0]),load_image_from_url(f[1]),prompt,fps,duration)

        out=f"/tmp/{job}.mp4"
        frames_to_mp4(frames,out,fps)
        url=upload_to_b2(out,f"{job}.mp4",B2_BUCKET,B2_KEY,B2_SECRET)

        resp={"status":"completed","job_id":job,"video_url":url}
        if callback: requests.post(callback,json=resp)
        return resp
    except Exception as e:
        err={"status":"error","job_id":job,"message":str(e)}
        if callback: requests.post(callback,json=err)
        return err

runpod.serverless.start({"handler":handler})
