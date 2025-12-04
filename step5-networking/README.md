# Step 5: 네트워킹 실습

이 단계에서는 Docker 네트워크를 사용하여 컨테이너 간 통신을 설정하는 방법을 배워봅니다.

## 실습 내용

1. Docker 네트워크 이해하기
2. 여러 네트워크 구성하기
3. 서비스 간 통신 설정하기
4. 네트워크 격리 이해하기

## Docker 네트워크의 종류

### 1. Bridge Network (기본)
- 같은 호스트 내의 컨테이너 간 통신
- 가장 일반적으로 사용되는 네트워크 타입
- 기본적으로 `bridge` 드라이버 사용

### 2. Host Network
- 컨테이너가 호스트의 네트워크를 직접 사용
- 성능이 좋지만 격리가 약함

### 3. Overlay Network
- 여러 호스트 간의 컨테이너 통신 (Docker Swarm)

## 실습 순서

### 1. 프로젝트 구조 확인
```bash
tree
# 또는
ls -R
```

### 2. 모든 서비스 시작
```bash
docker-compose up -d
```

### 3. 네트워크 확인
```bash
# 생성된 네트워크 목록
docker network ls

# 특정 네트워크 상세 정보
docker network inspect docker-ex_frontend-network
docker network inspect docker-ex_backend-network
```

### 4. 웹 브라우저에서 확인
```
http://localhost:3000
```

"Backend 연결 테스트" 버튼을 클릭하여 Frontend에서 Backend로의 통신을 테스트해보세요!

### 5. Backend API 직접 테스트
```bash
# Backend API 호출
curl http://localhost:5000/api/health

# 또는 브라우저에서
# http://localhost:5000/api/health
```

### 6. 컨테이너 간 통신 테스트
```bash
# Frontend 컨테이너에서 Backend로 통신
docker-compose exec frontend wget -qO- http://backend:5000/api/health

# Backend 컨테이너에서 Database로 통신 (ping 테스트)
docker-compose exec backend ping -c 3 db
```

### 7. 실행 중인 컨테이너 확인
```bash
docker-compose ps
```

### 8. 서비스 중지 및 삭제
```bash
docker-compose down
```

## 네트워크 구조 설명

### Frontend Network
- `frontend` 서비스만 연결
- 외부에서 접근 가능 (포트 3000)

### Backend Network
- `frontend`, `backend`, `db` 서비스가 모두 연결
- `frontend`는 두 네트워크 모두에 연결되어 있음
- `db`는 외부 접근 불가 (포트 노출 없음)

### 서비스 이름으로 통신
- 같은 네트워크에 있는 서비스는 서비스 이름으로 통신 가능
- 예: `http://backend:5000` (내부 통신)
- 예: `http://localhost:5000` (외부 접근)

### 네트워크 통신 경로
- **frontend → backend 통신**: `backend-network`를 통해 통신합니다
  - frontend와 backend가 모두 `backend-network`에 연결되어 있기 때문입니다
  - frontend가 여러 네트워크에 연결되어 있어도, 같은 네트워크에 있는 서비스와는 해당 네트워크를 통해 통신합니다
- **frontend-network의 역할**: 현재는 frontend만 있어서 실제 통신에는 사용되지 않지만, 향후 다른 서비스를 추가하거나 네트워크를 분리할 때 활용할 수 있습니다
- **네트워크 설정 위치**: 각 서비스의 `networks` 섹션에서 명시적으로 정의해야 하며, 서비스가 속할 네트워크를 지정해야 합니다

## 네트워크 관리 명령어

```bash
# 네트워크 목록
docker network ls

# 네트워크 생성
docker network create my-network

# 네트워크 상세 정보
docker network inspect my-network

# 네트워크에 컨테이너 연결
docker network connect my-network container-name

# 네트워크에서 컨테이너 분리
docker network disconnect my-network container-name

# 네트워크 삭제
docker network rm my-network

# 사용하지 않는 네트워크 모두 삭제
docker network prune
```

## 보안 고려사항

1. **데이터베이스 격리**: `db` 서비스는 외부 포트를 노출하지 않아 외부에서 직접 접근할 수 없습니다.

2. **네트워크 분리**: Frontend와 Backend를 다른 네트워크로 분리하여 보안을 강화할 수 있습니다.

3. **서비스 이름**: 내부 통신 시에는 서비스 이름을 사용하고, 외부 접근 시에만 포트 매핑을 사용합니다.

## 실습 팁

1. `docker network inspect`로 네트워크에 연결된 컨테이너를 확인해보세요
2. 컨테이너 내부에서 `ping` 명령어로 다른 서비스와의 통신을 테스트해보세요
3. 네트워크를 분리하여 보안을 강화하는 방법을 실험해보세요

## 다음 단계

축하합니다! Docker의 기본 개념을 모두 배웠습니다! 🎉

이제 다음 주제들을 더 깊이 학습해보세요:
- Dockerfile 최적화 (멀티 스테이지 빌드)
- Docker Swarm (오케스트레이션)
- Kubernetes (더 고급 오케스트레이션)
- CI/CD 파이프라인에 Docker 통합

