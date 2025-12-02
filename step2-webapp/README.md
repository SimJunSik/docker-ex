# Step 2: 웹 애플리케이션 실습

이 단계에서는 실제 웹 애플리케이션을 Docker 컨테이너로 실행해봅니다.

## 실습 내용

1. 웹 애플리케이션을 위한 Dockerfile 작성
2. 포트 매핑 이해하기
3. 컨테이너에서 웹 서버 실행하기

## 실습 순서

### 1. 이미지 빌드
```bash
docker build -t my-webapp .
```

### 2. 컨테이너 실행 (포트 매핑)
```bash
docker run -d -p 8080:80 --name my-web-container my-webapp
```

명령어 설명:
- `-d`: 백그라운드에서 실행 (detached mode)
- `-p 8080:80`: 호스트의 8080 포트를 컨테이너의 80 포트에 매핑
  - 형식: `호스트포트:컨테이너포트`
- `--name my-web-container`: 컨테이너에 이름 지정

### 3. 웹 브라우저에서 확인
브라우저를 열고 다음 주소로 접속:
```
http://localhost:8080
```

### 4. 실행 중인 컨테이너 확인
```bash
docker ps
```

### 5. 컨테이너 로그 확인
```bash
docker logs my-web-container
```

### 6. 컨테이너 중지
```bash
docker stop my-web-container
```

### 7. 컨테이너 삭제
```bash
docker rm my-web-container
```

## 주요 개념

### 포트 매핑 (-p 옵션)
- 컨테이너는 격리된 환경에서 실행됩니다
- 외부에서 접근하려면 포트를 매핑해야 합니다
- `-p 호스트포트:컨테이너포트` 형식으로 사용합니다

### COPY 명령어
- 호스트의 파일을 컨테이너 이미지로 복사합니다
- 빌드 시점에 실행됩니다

### EXPOSE 명령어
- 컨테이너가 사용하는 포트를 문서화합니다
- 실제로 포트를 열지는 않습니다 (포트 매핑이 필요합니다)

## 다음 단계

이제 단일 컨테이너를 다뤘으니, Step 3에서 여러 컨테이너를 함께 관리하는 docker-compose를 배워봅시다!

