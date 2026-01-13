# -------------------------------下記はpythonのバージョンが変わるごとに変更して-------------------------------
FROM python:3.13-slim-bookworm

# -------------------------------下記は変更禁止-------------------------------
# setup non-root user
ARG USERNAME=python_with_docker

# install git and create user and group
RUN apt-get update \
    && apt-get install -y git \
    && groupadd -r $USERNAME \
    && useradd -r -m -g $USERNAME $USERNAME \
    && rm -rf /var/lib/apt/lists/*

USER $USERNAME

WORKDIR /home/$USERNAME