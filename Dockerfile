FROM runpod/base:0.4.0-cuda12.1

RUN apt-get update && apt-get install -y ffmpeg libsm6 libxext6 libgl1 libglib2.0-0 && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY requirements.txt .
RUN pip install --upgrade pip && pip install -r requirements.txt
COPY . .
CMD ["python3","-u","handler.py"]
