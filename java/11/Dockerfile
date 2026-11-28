FROM        --platform=$TARGETOS/$TARGETARCH ghcr.io/pterodactyl/yolks:java_11

# temporarily elevate perms
USER root

# install jemalloc
RUN apt-get update -y && apt-get install -y libjemalloc2 && rm -rf /var/lib/apt/lists/*

# tell java to use jemalloc
ENV LD_PRELOAD=/usr/lib/x86_64-linux-gnu/libjemalloc.so.2

# go back to container user
USER container
