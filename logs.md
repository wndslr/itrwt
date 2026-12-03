make up

```bash
wnd@wndArch ~/U/4/i/l/itr-wt-02-2026-feature-lesson-3> make up
docker compose up --build
WARN[0000] buildx Docker CLI plugin not found: falling back to the classic builder. BuildKit-only build features (multi-arch, secrets, ssh, additional contexts, ...) will not be available 
Sending build context to Docker daemon  7.163kB
Step 1/10 : FROM python:3.13-slim
3.13-slim: Pulling from library/python
c088b11f575c: Pull complete 
0a69011ed158: Pull complete 
3b257888febe: Pull complete 
40748add9f4f: Already exists 
0e3da8befc85: Download complete 
7a0cf29f9ac5: Download complete 
Digest: sha256:168d3a5d10f2152f8e8d77b6843ac82c22a846cfefeef7afdf9aa630404e82a7
Status: Downloaded newer image for python:3.13-slim
 ---> 168d3a5d10f2
Step 2/10 : COPY --from=ghcr.io/astral-sh/uv:0.13.1 /uv /uvx /bin/
0.13.1: Pulling from astral-sh/uv
f2eb7853ff11: Pull complete 
cd3991183762: Pull complete 
a9e25778e48e: Download complete 
63420b9b4240: Download complete 
Digest: sha256:4a1f3666816dafadd20ceb71eac9a7d56d7ef30279f7d64048519ab901ada336
Status: Downloaded newer image for ghcr.io/astral-sh/uv:0.13.1
 ---> 99a7bf652b44
Step 3/10 : ENV PYTHONDONTWRITEBYTECODE=1     PYTHONUNBUFFERED=1     UV_PROJECT_ENVIRONMENT=/opt/venv     UV_LINK_MODE=copy     PATH="/opt/venv/bin:$PATH"
 ---> Running in 405d63bbcd0e
 ---> Removed intermediate container 405d63bbcd0e
 ---> 336de2d23f26
Step 4/10 : COPY pyproject.toml uv.lock .python-version ./
 ---> 61c5513606e0
Step 5/10 : RUN uv sync --frozen --no-install-project
 ---> Running in dac121a5c8f7
Using CPython 3.13.18 interpreter at: /usr/local/bin/python3.13
Creating virtual environment at: /opt/venv
Checked in 0.00ms
 ---> Removed intermediate container dac121a5c8f7
 ---> 0570c156edba
Step 6/10 : WORKDIR /app
 ---> Running in adf42053f1df
 ---> Removed intermediate container adf42053f1df
 ---> 571da41ec00e
Step 7/10 : RUN uv sync --frozen
 ---> Running in 4dd9f2e674d2
Checked in 0.00ms
 ---> Removed intermediate container 4dd9f2e674d2
 ---> 5b745a07b09c
Step 8/10 : COPY . .
 ---> 5fe0c6f37835
Step 9/10 : CMD ["sleep", "infinity"]
 ---> Running in c0b91bb787fb
 ---> Removed intermediate container c0b91bb787fb
 ---> b7b489ca702e
Step 10/10 : LABEL com.docker.compose.image.builder=classic
 ---> Running in 22efe067bee5
 ---> Removed intermediate container 22efe067bee5
 ---> 7649e6de614e
Successfully built 7649e6de614e
Successfully tagged itr-wt-02-2026-feature-lesson-3-app:latest
[+] up 3/3
 ✔ Image itr-wt-02-2026-feature-lesson-3-app       Built                       28.8s
 ✔ Network itr-wt-02-2026-feature-lesson-3_default Created                      0.0s
 ✔ Container itr-wt-02-2026-feature-lesson-3-app-1 Created                      0.0s
Attaching to app-1
app-1  | Serving HTTP on 0.0.0.0 port 8000 (http://0.0.0.0:8000/) ...
app-1  | 172.23.0.1 - - [03/Dec/2026 06:45:25] "GET / HTTP/1.1" 200 -
app-1  | 172.23.0.1 - - [03/Dec/2026 06:45:25] code 404, message File not found
app-1  | 172.23.0.1 - - [03/Dec/2026 06:45:25] "GET /favicon.ico HTTP/1.1" 404 -
```

python main.py из корня проекта

```bash
wnd@wndArch ~/U/4/i/l/itr-wt-02-2026-feature-lesson-3> python main.py
Иван Иванов пишет: некоторый текст
Иван Иванов: отличный пост
```

docker

```bash
wnd@wndArch ~/U/4/i/l/itr-wt-02-2026-feature-lesson-3> docker compose build --no-cache
WARN[0000] buildx Docker CLI plugin not found: falling back to the classic builder. BuildKit-only build features (multi-arch, secrets, ssh, additional contexts, ...) will not be available 
Sending build context to Docker daemon  9.314kB
Step 1/10 : FROM python:3.13-slim
 ---> 168d3a5d10f2
Step 2/10 : COPY --from=ghcr.io/astral-sh/uv:0.13.1 /uv /uvx /bin/
 ---> 0eda4ced17e6
Step 3/10 : ENV PYTHONDONTWRITEBYTECODE=1     PYTHONUNBUFFERED=1     UV_PROJECT_ENVIRONMENT=/opt/venv     UV_LINK_MODE=copy     PATH="/opt/venv/bin:$PATH"
 ---> Running in 3a01a34eca75
 ---> Removed intermediate container 3a01a34eca75
 ---> 154d84df61a7
Step 4/10 : COPY pyproject.toml uv.lock .python-version ./
 ---> b019f83844e0
Step 5/10 : RUN uv sync --frozen --no-install-project
 ---> Running in 56575dc482f8
Using CPython 3.13.18 interpreter at: /usr/local/bin/python3.13
Creating virtual environment at: /opt/venv
Checked in 0.00ms
 ---> Removed intermediate container 56575dc482f8
 ---> 3feb20c26d22
Step 6/10 : WORKDIR /app
 ---> Running in 35bcf72f0735
 ---> Removed intermediate container 35bcf72f0735
 ---> f4b0344640eb
Step 7/10 : RUN uv sync --frozen
 ---> Running in 5eaf8138ec91
Checked in 0.00ms
 ---> Removed intermediate container 5eaf8138ec91
 ---> 0af10c1b191b
Step 8/10 : COPY . .
 ---> bd270b04beaa
Step 9/10 : CMD ["sleep", "infinity"]
 ---> Running in b4caa4d1fe1a
 ---> Removed intermediate container b4caa4d1fe1a
 ---> 60514183911e
Step 10/10 : LABEL com.docker.compose.image.builder=classic
 ---> Running in 325c6f9c7058
 ---> Removed intermediate container 325c6f9c7058
 ---> 671b5d9f7b70
Successfully built 671b5d9f7b70
Successfully tagged itr-wt-02-2026-feature-lesson-3-app:latest
[+] build 1/1
 ✔ Image itr-wt-02-2026-feature-lesson-3-app Built       
```

make shell (До изменения main.py)

```bash
wnd@wndArch ~/U/4/i/l/itr-wt-02-2026-feature-lesson-3> make shell
docker compose run --rm --no-deps app bash
[+] run 1/1
 ✔ Container itr-wt-02-2026-feature-lesson-3-app-run-23dab386887f Created       0.0s
root@b2fc5205cbc5:/app# python main.py 
Иван Иванов пишет: некоторый текст
Иван Иванов: отличный пост
root@b2fc5205cbc5:/app# exit
exit

```

make shell (После изменения main.py)

```bash
wnd@wndArch ~/U/4/i/l/itr-wt-02-2026-feature-lesson-3> make shell
docker compose run --rm --no-deps app bash
[+] run 1/1
 ✔ Container itr-wt-02-2026-feature-lesson-3-app-run-1af9869895c7 Created       0.0s
root@3bb2a8284870:/app# python main.py 
Иван Иванов пишет: измененный текст
Иван Иванов: отличный пост
root@3bb2a8284870:/app# exit
exit
```

make up

```bash
wnd@wndArch ~/U/4/i/l/itr-wt-02-2026-feature-lesson-3> make up
docker compose up --build
WARN[0000] buildx Docker CLI plugin not found: falling back to the classic builder. BuildKit-only build features (multi-arch, secrets, ssh, additional contexts, ...) will not be available 
Sending build context to Docker daemon  9.311kB
Step 1/10 : FROM python:3.13-slim
 ---> 168d3a5d10f2
Step 2/10 : COPY --from=ghcr.io/astral-sh/uv:0.13.1 /uv /uvx /bin/
 ---> Using cache
 ---> 0eda4ced17e6
Step 3/10 : ENV PYTHONDONTWRITEBYTECODE=1     PYTHONUNBUFFERED=1     UV_PROJECT_ENVIRONMENT=/opt/venv     UV_LINK_MODE=copy     PATH="/opt/venv/bin:$PATH"
 ---> Using cache
 ---> 154d84df61a7
Step 4/10 : COPY pyproject.toml uv.lock .python-version ./
 ---> Using cache
 ---> b019f83844e0
Step 5/10 : RUN uv sync --frozen --no-install-project
 ---> Using cache
 ---> 3feb20c26d22
Step 6/10 : WORKDIR /app
 ---> Using cache
 ---> f4b0344640eb
Step 7/10 : RUN uv sync --frozen
 ---> Using cache
 ---> 0af10c1b191b
Step 8/10 : COPY . .
 ---> 14557daa84f4
Step 9/10 : CMD ["sleep", "infinity"]
 ---> Running in 398ca3f570e4
 ---> Removed intermediate container 398ca3f570e4
 ---> 64a3f78b113e
Step 10/10 : LABEL com.docker.compose.image.builder=classic
 ---> Running in 56ed5e8001cb
 ---> Removed intermediate container 56ed5e8001cb
 ---> 9292bf80b87d
Successfully built 9292bf80b87d
Successfully tagged itr-wt-02-2026-feature-lesson-3-app:latest
[+] up 2/2
 ✔ Image itr-wt-02-2026-feature-lesson-3-app       Built                        0.9s
 ✔ Container itr-wt-02-2026-feature-lesson-3-app-1 Recreated                   10.2s
Attaching to app-1
app-1  | Serving HTTP on 0.0.0.0 port 8000 (http://0.0.0.0:8000/) ...
app-1  | 172.23.0.1 - - [03/Dec/2026 06:49:05] "GET / HTTP/1.1" 200 -
app-1  | 172.23.0.1 - - [03/Dec/2026 06:49:06] code 404, message File not found
app-1  | 172.23.0.1 - - [03/Dec/2026 06:49:06] "GET /favicon.ico HTTP/1.1" 404 -
```
