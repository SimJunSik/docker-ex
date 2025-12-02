# Step 4: 볼륨(Volumes) 실습

이 단계에서는 Docker 볼륨을 사용하여 데이터를 영속적으로 저장하고 공유하는 방법을 배워봅니다.

## 실습 내용

1. 바인드 마운트 (Bind Mount) 이해하기
2. 볼륨 (Volume) 사용하기
3. 여러 컨테이너 간 데이터 공유하기

## 볼륨의 종류

### 1. 바인드 마운트 (Bind Mount)
- 호스트의 특정 디렉토리를 컨테이너에 직접 마운트
- 개발 시 코드 변경사항을 즉시 반영할 때 유용
- 형식: `./host-path:/container-path`

### 2. 볼륨 (Volume)
- Docker가 관리하는 저장소
- 여러 컨테이너가 공유할 수 있음
- 컨테이너 삭제 후에도 데이터가 유지됨
- 형식: `volume-name:/container-path`

## 실습 순서

### 1. docker-compose.yml 확인
```bash
cat docker-compose.yml
```

### 2. 서비스 시작
```bash
docker-compose up -d
```

### 3. 웹 브라우저에서 확인
```
http://localhost:8080
```

### 4. 파일 수정 실험
`html/index.html` 파일을 수정해보세요. 브라우저를 새로고침하면 변경사항이 바로 반영됩니다!

```bash
# 파일 수정 예시
echo "<h2>수정된 내용입니다!</h2>" >> html/index.html
```

### 5. 볼륨 확인
```bash
# 볼륨 목록 보기
docker volume ls

# 볼륨 상세 정보
docker volume inspect docker-ex_app-data
```

### 6. processor 서비스의 로그 확인
```bash
docker-compose logs processor
```

### 7. 볼륨 내부 데이터 확인
```bash
# 볼륨이 마운트된 컨테이너에서 확인
docker-compose exec processor cat /data/log.txt
```

### 8. 서비스 중지 및 삭제
```bash
# 볼륨은 유지됨
docker-compose down

# 볼륨까지 삭제
docker-compose down -v
```

## 실습 예제 설명

### 바인드 마운트
```yaml
volumes:
  - ./html:/usr/share/nginx/html
```
- 호스트의 `html` 디렉토리가 컨테이너의 `/usr/share/nginx/html`에 마운트됩니다
- 호스트에서 파일을 수정하면 컨테이너에서도 즉시 반영됩니다

### 볼륨 마운트
```yaml
volumes:
  - app-data:/app/data
  - app-data:/data
```
- `app-data` 볼륨이 여러 컨테이너에 마운트됩니다
- `editor`와 `processor` 서비스가 같은 볼륨을 공유합니다

## 볼륨 관리 명령어

```bash
# 볼륨 목록
docker volume ls

# 볼륨 생성
docker volume create my-volume

# 볼륨 상세 정보
docker volume inspect my-volume

# 볼륨 삭제
docker volume rm my-volume

# 사용하지 않는 볼륨 모두 삭제
docker volume prune
```

## 언제 무엇을 사용할까?

### 바인드 마운트 사용 시기
- 개발 환경에서 코드를 수정하고 즉시 테스트할 때
- 설정 파일을 호스트에서 관리할 때
- 로그 파일을 호스트에서 확인할 때

### 볼륨 사용 시기
- 데이터베이스 데이터 저장
- 여러 컨테이너가 데이터를 공유할 때
- 컨테이너 삭제 후에도 데이터를 유지해야 할 때
- 프로덕션 환경

## 다음 단계

이제 볼륨을 이해했으니, Step 5에서 네트워킹에 대해 더 자세히 배워봅시다!

