FROM        --platform=$TARGETOS/$TARGETARCH eclipse-temurin:26-jdk

LABEL       org.opencontainers.image.source="https://github.com/tscmc/ptero-yolks"
LABEL       org.opencontainers.image.licenses=MIT

RUN         apt-get update -y \
            && apt-get install -y lsof curl ca-certificates openssl git tar sqlite3 fontconfig libfreetype6 tzdata iproute2 libstdc++6 libjemalloc2 \
            && useradd -d /home/container -m container \
            && apt-get clean \
            && rm -rf /var/lib/apt/lists/*

ENV         LD_PRELOAD=/usr/lib/x86_64-linux-gnu/libjemalloc.so.2

USER        container
ENV         USER=container HOME=/home/container
WORKDIR     /home/container

COPY        ./entrypoint.sh /entrypoint.sh
CMD         [ "/bin/bash", "/entrypoint.sh" ]
