import torch
from diffusers import DiffusionPipeline

MODEL="Wan-AI/Wan2.2-I2V-A14B"
pipe=None

def load_pipe():
    global pipe
    if pipe is None:
        pipe=DiffusionPipeline.from_pretrained(MODEL, torch_dtype=torch.float16).to("cuda")
        torch.backends.cudnn.benchmark=True
        torch.set_grad_enabled(False)
    return pipe

def run_i2v(img,prompt,fps,duration):
    p=load_pipe()
    return p(prompt=prompt,image=img,num_frames=fps*duration,guidance_scale=1.5).frames

def run_f2f(i1,i2,prompt,fps,duration):
    p=load_pipe()
    return p(prompt=prompt,image=i1,image_end=i2,num_frames=fps*duration,guidance_scale=1.5).frames
