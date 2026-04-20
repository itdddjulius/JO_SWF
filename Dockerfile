FROM python:3.12-slim
WORKDIR /app
COPY app/ /app/
ENV HEADLESS_MODE=1
ENV SWF_PATH=/workspace/input/sample.swf
ENV OUTPUT_DIR=/workspace/output
CMD ["python", "generate_player.py"]
