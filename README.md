# Docker 기본 개념 실습 가이드

이 프로젝트는 Docker의 기본 개념을 단계별로 학습할 수 있도록 구성되었습니다.

## 📚 Docker 기본 개념

### Docker란?
Docker는 컨테이너 기반 가상화 플랫폼입니다. 애플리케이션을 컨테이너로 패키징하여 어디서든 동일한 환경에서 실행할 수 있게 해줍니다.

### 주요 개념

1. **이미지(Image)**: 컨테이너를 만들기 위한 템플릿 (읽기 전용)
2. **컨테이너(Container)**: 이미지를 실행한 인스턴스 (실행 중인 프로세스)
3. **Dockerfile**: 이미지를 빌드하기 위한 명령어들이 담긴 파일
4. **볼륨(Volume)**: 컨테이너와 호스트 간 데이터를 공유하는 방법
5. **네트워크(Network)**: 컨테이너 간 통신을 위한 네트워크

## 🚀 실습 단계

### Step 1: 기본 Dockerfile 실습
가장 간단한 Dockerfile을 작성하고 이미지를 빌드해봅니다.

```bash
cd step1-basic
docker build -t my-first-image .
docker run my-first-image
```

### Step 2: 웹 애플리케이션 실습
간단한 웹 애플리케이션을 컨테이너로 실행해봅니다.

```bash
cd step2-webapp
docker build -t my-webapp .
docker run -p 8080:80 my-webapp
```

### Step 3: Docker Compose 실습
여러 컨테이너를 함께 관리하는 docker-compose를 배워봅니다.

```bash
cd step3-compose
docker-compose up
```

### Step 4: 볼륨(Volumes) 실습
데이터 영속성을 위한 볼륨 사용법을 배워봅니다.

```bash
cd step4-volumes
docker-compose up
```

### Step 5: 네트워킹 실습
컨테이너 간 통신과 네트워크 설정을 배워봅니다.

```bash
cd step5-networking
docker-compose up
```

## 📖 기본 명령어

### 이미지 관련
- `docker images`: 이미지 목록 보기
- `docker build -t 이름:태그 .`: 이미지 빌드
- `docker rmi 이미지명`: 이미지 삭제

### 컨테이너 관련
- `docker ps`: 실행 중인 컨테이너 목록
- `docker ps -a`: 모든 컨테이너 목록
- `docker run 이미지명`: 컨테이너 실행
- `docker stop 컨테이너ID`: 컨테이너 중지
- `docker rm 컨테이너ID`: 컨테이너 삭제
- `docker logs 컨테이너ID`: 컨테이너 로그 보기

### 기타
- `docker-compose up`: docker-compose로 컨테이너 실행
- `docker-compose down`: docker-compose로 컨테이너 중지 및 삭제

## 💡 팁

1. 각 단계를 순서대로 따라해보세요
2. 명령어를 직접 입력해보면서 익혀보세요
3. 에러가 발생하면 에러 메시지를 자세히 읽어보세요
4. `docker --help` 또는 `docker 명령어 --help`로 도움말을 확인할 수 있습니다

