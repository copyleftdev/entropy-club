FROM python:3.14-slim
WORKDIR /app
ENV BIND=0.0.0.0 PYTHONDONTWRITEBYTECODE=1
COPY engine.py web.py score.py test_gym.py club.js style.css ./
COPY hard.py test_hard.py ./
COPY docs/hard.* ./docs/
USER 10001:10001
RUN python -m unittest
EXPOSE 8080
HEALTHCHECK --interval=5s --timeout=3s CMD ["python","-c","import urllib.request; urllib.request.urlopen('http://127.0.0.1:8080/health',timeout=2)"]
CMD ["python","web.py"]
