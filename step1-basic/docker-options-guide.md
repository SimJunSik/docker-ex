# Docker 명령어 옵션 가이드

## `-it` 옵션 상세 설명

### 구성 요소
`-it`는 두 개의 옵션을 합친 것입니다:

- **`-i`** (interactive): 대화형 모드
  - 표준 입력(STDIN)을 열어둡니다
  - 사용자의 입력을 받을 수 있게 합니다
  
- **`-t`** (tty): 터미널 할당
  - 가상 터미널(TTY)을 할당합니다
  - 프롬프트, 색상, 커서 이동 등 터미널 기능을 사용할 수 있게 합니다

### 사용 예시

```bash
# 대화형 모드로 컨테이너 실행
docker run -it alpine sh

# -i만 사용하면 (터미널 없이)
docker run -i alpine sh
# 입력은 받지만 터미널 기능이 제한적입니다

# -t만 사용하면 (대화형 없이)
docker run -t alpine sh
# 터미널은 있지만 입력을 받을 수 없습니다
```

### 언제 사용하나요?
- 컨테이너 내부에서 명령어를 직접 실행하고 싶을 때
- 디버깅이나 탐색이 필요할 때
- 대화형 프로그램을 실행할 때

## 다른 주요 옵션들

### `-d` (detached)
백그라운드에서 실행

```bash
docker run -d nginx
# 컨테이너가 백그라운드에서 실행됩니다
```

### `-p` (publish)
포트 매핑

```bash
docker run -p 8080:80 nginx
# 호스트의 8080 포트 → 컨테이너의 80 포트
```

### `-v` (volume)
볼륨 마운트

```bash
docker run -v /host/path:/container/path nginx
# 호스트 디렉토리를 컨테이너에 마운트
```

### `--name`
컨테이너에 이름 지정

```bash
docker run --name my-container nginx
# 컨테이너 이름을 'my-container'로 지정
```

### `--rm`
컨테이너 종료 시 자동 삭제

```bash
docker run --rm alpine echo "hello"
# 명령어 실행 후 컨테이너가 자동으로 삭제됩니다
```

### `-e` (environment)
환경 변수 설정

```bash
docker run -e MY_VAR=value nginx
# 환경 변수 MY_VAR를 'value'로 설정
```

### `-w` (workdir)
작업 디렉토리 설정

```bash
docker run -w /app alpine pwd
# /app 디렉토리에서 명령어 실행
```

## 옵션 조합 예시

```bash
# 여러 옵션을 함께 사용
docker run -it -d -p 8080:80 --name my-web nginx

# 또는 짧게
docker run -itd -p 8080:80 --name my-web nginx
```

## 옵션 순서
Docker 명령어에서 옵션의 순서는 일반적으로 중요하지 않지만, 관례적으로:
1. 단일 문자 옵션 (`-it`, `-d`, `-p` 등)
2. 긴 옵션 (`--name`, `--rm` 등)
3. 이미지 이름
4. 명령어 (CMD를 덮어쓸 때)

```bash
# 올바른 예
docker run -it --name my-container alpine sh

# 이것도 작동하지만 관례적이지 않음
docker run alpine -it --name my-container sh
```

## `sh` 또는 `bash`를 붙여야 하나요?

**답: 상황에 따라 다릅니다!**

### CMD가 정의된 경우

Dockerfile에 `CMD`가 정의되어 있으면, 그것이 기본 실행 명령어입니다:

```bash
# Dockerfile에 CMD ["nginx", "-g", "daemon off;"]가 있는 경우
docker run -it nginx
# → nginx가 실행됩니다 (대화형이지만 nginx 프로세스)

# CMD를 덮어쓰고 쉘을 실행하려면
docker run -it nginx sh
# → sh 쉘이 실행됩니다 (대화형 모드로 명령어 입력 가능)
```

### CMD가 없는 경우

```bash
# alpine 이미지는 기본 CMD가 없거나 종료됩니다
docker run -it alpine
# → 컨테이너가 바로 종료됩니다

# 쉘을 명시적으로 실행해야 합니다
docker run -it alpine sh
# → sh 쉘이 실행되어 대화형 모드로 사용 가능
```

### 언제 `sh`/`bash`를 붙이나요?

1. **대화형 모드로 컨테이너 내부 탐색이 필요할 때**
   ```bash
   docker run -it alpine sh
   # 컨테이너 내부에서 ls, cd, cat 등 명령어 사용 가능
   ```

2. **CMD를 덮어쓰고 다른 명령어를 실행할 때**
   ```bash
   docker run -it nginx sh
   # nginx 대신 sh를 실행
   ```

3. **특정 명령어를 실행할 때**
   ```bash
   docker run -it alpine sh -c "ls -la && pwd"
   # sh를 실행하고 명령어 전달
   ```

### 언제 붙이지 않나요?

1. **정상적인 애플리케이션 실행**
   ```bash
   docker run -d nginx
   # nginx를 정상적으로 실행 (백그라운드)
   ```

2. **CMD에 정의된 명령어를 그대로 실행할 때**
   ```bash
   docker run my-app
   # Dockerfile의 CMD가 실행됩니다
   ```

### 실전 예시

```bash
# 1. nginx 정상 실행 (CMD 사용)
docker run -d -p 8080:80 nginx

# 2. nginx 컨테이너 내부 탐색 (CMD 덮어쓰기)
docker run -it nginx sh
# 컨테이너 내부에서:
# ls -la /etc/nginx
# cat /etc/nginx/nginx.conf
# exit

# 3. alpine에서 명령어 실행 (CMD 없음)
docker run alpine echo "hello"
# → "hello" 출력 후 종료

# 4. alpine 대화형 모드 (sh 필요)
docker run -it alpine sh
# → 쉘이 실행되어 명령어 입력 가능

# 5. 한 줄 명령어 실행
docker run alpine sh -c "ls -la && echo done"
```

### 요약

- **`sh`/`bash`를 붙이는 경우**: 대화형 모드로 컨테이너 내부를 탐색하거나, CMD를 덮어쓸 때
- **붙이지 않는 경우**: Dockerfile의 CMD를 그대로 실행할 때
- **`-it`와 `sh`는 함께 사용**: 대화형 쉘을 원할 때 둘 다 사용

## 실습

```bash
# 1. 대화형 모드로 실행 (sh 필요)
docker run -it alpine sh
# 컨테이너 내부에서 명령어 실행 가능

# 2. 백그라운드 실행 (sh 불필요)
docker run -d --name my-nginx -p 8080:80 nginx

# 3. 환경 변수와 함께 실행
docker run -it -e MY_NAME=John alpine sh -c "echo Hello $MY_NAME"

# 4. 볼륨 마운트와 함께 실행
docker run -it -v $(pwd):/workspace alpine sh

# 5. CMD 그대로 실행
docker run my-custom-image
# Dockerfile의 CMD가 실행됩니다
```

