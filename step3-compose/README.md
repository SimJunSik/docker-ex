# Step 3: Docker Compose 실습

이 단계에서는 여러 컨테이너를 함께 관리하는 docker-compose를 배워봅니다.

## 실습 내용

1. docker-compose.yml 파일 작성
2. 여러 서비스를 함께 실행하기
3. 서비스 간 의존성 설정
4. 네트워크와 볼륨 사용하기

## 실습 순서

### 1. docker-compose.yml 확인
```bash
cat docker-compose.yml
```

### 2. 모든 서비스 시작
```bash
docker-compose up
```

또는 백그라운드에서 실행:
```bash
docker-compose up -d
```

### 3. 실행 중인 서비스 확인
```bash
docker-compose ps
```

또는:
```bash
docker ps
```

### 4. 웹 브라우저에서 확인
```
http://localhost:8080
```

### 5. 로그 확인
```bash
# 모든 서비스의 로그
docker-compose logs

# 특정 서비스의 로그
docker-compose logs web
docker-compose logs db
```

### 6. 서비스 중지
```bash
docker-compose stop
```

### 7. 서비스 중지 및 삭제
```bash
docker-compose down
```

볼륨까지 삭제하려면:
```bash
docker-compose down -v
```

## docker-compose.yml 주요 개념

### services
- 실행할 컨테이너들을 정의합니다
- 각 서비스는 하나의 컨테이너입니다

### build
- Dockerfile을 사용하여 이미지를 빌드합니다
- `build: .`는 현재 디렉토리의 Dockerfile을 사용합니다

### image
- 미리 빌드된 이미지를 사용합니다
- `postgres:15-alpine`은 Docker Hub에서 가져옵니다

### ports
- 포트 매핑을 설정합니다
- `"8080:80"`은 호스트 8080 → 컨테이너 80

### depends_on
- 서비스 간 의존성을 설정합니다
- `web` 서비스는 `db` 서비스가 시작된 후에 시작됩니다

### environment
- 환경 변수를 설정합니다
- 컨테이너 내부에서 사용할 수 있습니다

### volumes
- 데이터 영속성을 위한 볼륨을 마운트합니다
- `db-data`는 볼륨 이름입니다

### networks
- 서비스 간 통신을 위한 네트워크를 설정합니다
- 같은 네트워크에 있는 서비스는 서비스 이름으로 통신할 수 있습니다

## 실습 팁

1. `docker-compose up` 실행 후 로그를 확인해보세요
2. `docker-compose ps`로 실행 상태를 확인해보세요
3. `docker-compose logs -f`로 실시간 로그를 확인할 수 있습니다

## 다음 단계

이제 docker-compose를 이해했으니, Step 4에서 볼륨에 대해 더 자세히 배워봅시다!

