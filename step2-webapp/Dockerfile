# 웹 애플리케이션을 위한 Dockerfile
FROM nginx:alpine

# 호스트의 파일을 컨테이너로 복사
COPY index.html /usr/share/nginx/html/

# 포트 노출 (nginx는 기본적으로 80번 포트 사용)
EXPOSE 80

# nginx는 기본적으로 실행되므로 CMD는 생략 가능
# 하지만 명시적으로 작성하는 것이 좋습니다
CMD ["nginx", "-g", "daemon off;"]

