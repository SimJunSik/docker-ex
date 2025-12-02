# RUN mkdir 결과 확인 방법

## 방법 1: 빌드 중에 확인 (Dockerfile에 추가)

Dockerfile에서 `ls` 명령어를 추가하면 빌드 시 확인할 수 있습니다:

```dockerfile
RUN mkdir ex
RUN ls -la /ex  # 또는 RUN ls -la | grep ex
```

빌드 시 출력에서 디렉토리 생성 여부를 확인할 수 있습니다.

## 방법 2: 컨테이너 실행 후 확인

### 2-1. 컨테이너를 대화형 모드로 실행
```bash
# 이미지 빌드
docker build -f Dockerfile.me -t my-test-image .

# 컨테이너를 대화형 모드로 실행 (bash 또는 sh 사용)
docker run -it my-test-image sh

# 컨테이너 내부에서 확인
ls -la /ex
# 또는
ls -la | grep ex
```

### 2-2. 컨테이너에서 명령어 직접 실행
```bash
# 이미지 빌드
docker build -f Dockerfile.me -t my-test-image .

# 컨테이너를 실행하고 바로 명령어 실행
docker run my-test-image ls -la /ex

# 또는 현재 디렉토리에서 찾기
docker run my-test-image ls -la | grep ex
```

## 방법 3: 빌드 로그 확인

빌드 시 `--progress=plain` 옵션을 사용하면 더 자세한 로그를 볼 수 있습니다:

```bash
docker build --progress=plain -f Dockerfile.me -t my-test-image .
```

## 방법 4: 중간 레이어 확인

빌드 중간에 멈추고 확인하려면 임시로 CMD를 변경:

```dockerfile
RUN mkdir ex
CMD ["sh", "-c", "ls -la /ex && echo '디렉토리 확인 완료'"]
```

## 실습 예제

현재 Dockerfile.me를 사용한 전체 예제:

```bash
# 1. 이미지 빌드 (빌드 로그에서 확인)
docker build -f Dockerfile.me -t my-test-image .

# 2. 컨테이너 실행하여 확인
docker run my-test-image ls -la /ex

# 3. 대화형 모드로 들어가서 확인
docker run -it my-test-image sh
# 컨테이너 내부에서:
# ls -la /ex
# exit
```

## Docker 옵션 설명

### `-it` 옵션
`-it`는 두 옵션을 합친 것입니다:
- **`-i`** (interactive): 대화형 모드 활성화
  - 표준 입력(STDIN)을 열어둡니다
  - 컨테이너와 상호작용할 수 있게 합니다
- **`-t`** (tty): 터미널 할당
  - 가상 터미널(TTY)을 할당합니다
  - 프롬프트와 색상 출력을 사용할 수 있게 합니다

**`-it`를 함께 사용하면**: 컨테이너를 대화형 터미널 모드로 실행하여, 마치 SSH로 서버에 접속한 것처럼 명령어를 입력하고 결과를 볼 수 있습니다.

### 다른 옵션들
- **`-d`** (detached): 백그라운드에서 실행
- **`-p`** (publish): 포트 매핑 (예: `-p 8080:80`)
- **`-v`** (volume): 볼륨 마운트
- **`--name`**: 컨테이너에 이름 지정
- **`--rm`**: 컨테이너 종료 시 자동 삭제

## 참고사항

- `mkdir ex`는 현재 작업 디렉토리에 `ex` 디렉토리를 만듭니다
- 절대 경로를 사용하려면: `RUN mkdir /ex`
- 상대 경로는 WORKDIR에 따라 달라집니다
- `-p` 옵션을 사용하면 부모 디렉토리도 함께 생성: `RUN mkdir -p /path/to/ex`

