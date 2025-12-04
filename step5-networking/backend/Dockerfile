FROM python:3.11-alpine

WORKDIR /app

# 필요한 패키지 설치
RUN pip install flask requests

# 애플리케이션 파일 복사
COPY app.py .

# 포트 노출
EXPOSE 5000

# 애플리케이션 실행
CMD ["python", "app.py"]

