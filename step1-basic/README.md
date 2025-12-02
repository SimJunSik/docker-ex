# Step 1: 기본 Dockerfile 실습

이 단계에서는 가장 기본적인 Dockerfile을 작성하고 이미지를 빌드해봅니다.

## 실습 내용

1. Dockerfile의 기본 구조 이해
2. 이미지 빌드하기
3. 컨테이너 실행하기

## 실습 순서

### 1. Dockerfile 확인
```bash
cat Dockerfile
```

### 2. 이미지 빌드
```bash
docker build -t my-first-image .
```

명령어 설명:
- `docker build`: 이미지를 빌드합니다
- `-t my-first-image`: 이미지 이름을 지정합니다
- `.`: 현재 디렉토리의 Dockerfile을 사용합니다

**참고**: 기본적으로 `Dockerfile`이라는 이름을 찾지만, 다른 이름도 사용할 수 있습니다:
```bash
# 다른 이름의 Dockerfile 사용하기
docker build -f Dockerfile.prod -t my-image:prod .
docker build -f Dockerfile.dev -t my-image:dev .
```
- `-f` 옵션: 사용할 Dockerfile의 경로를 지정합니다

### 3. 빌드된 이미지 확인
```bash
docker images
```

### 4. 컨테이너 실행
```bash
docker run my-first-image
```

### 5. 실행 중인 컨테이너 확인
```bash
docker ps
```

### 6. 모든 컨테이너 확인 (중지된 것 포함)
```bash
docker ps -a
```

## Dockerfile 설명

- **FROM**: 기본 이미지를 지정합니다. `alpine`은 매우 작은 리눅스 배포판입니다.
- **LABEL**: 이미지에 메타데이터를 추가합니다 (선택사항)
- **RUN**: 이미지 빌드 시 실행되는 명령어입니다
- **CMD**: 컨테이너가 시작될 때 실행되는 기본 명령어입니다

## Dockerfile 파일명에 대해

### 기본 규칙
- 기본적으로 `Dockerfile` (대소문자 구분)이라는 이름을 사용합니다
- `docker build .` 명령어는 현재 디렉토리에서 `Dockerfile`을 자동으로 찾습니다

### 다른 이름 사용하기
다른 이름의 Dockerfile도 사용할 수 있습니다:
- `Dockerfile.prod` (프로덕션용)
- `Dockerfile.dev` (개발용)
- `Dockerfile.test` (테스트용)
- `dockerfile` (소문자, 일부 시스템에서 작동)

다른 이름을 사용할 때는 `-f` 옵션을 사용합니다:
```bash
docker build -f Dockerfile.prod -t my-image:prod .
docker build -f Dockerfile.dev -t my-image:dev .
```

### 언제 다른 이름을 사용할까?
- 환경별로 다른 설정이 필요할 때 (개발/프로덕션)
- 여러 Dockerfile을 한 디렉토리에 둘 때
- 특정 목적의 Dockerfile을 구분할 때

## 다음 단계

이제 기본적인 Dockerfile을 이해했으니, Step 2로 넘어가서 실제 애플리케이션을 컨테이너화해봅시다!

