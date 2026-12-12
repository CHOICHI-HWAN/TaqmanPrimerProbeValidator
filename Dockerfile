# Container for the Nipah edition: only the ENVIRONMENT (snakemake, mafft, pixy ...) is baked in; the project folder is mounted at /app
# (docker-compose.yml), so your config/, data/ and output/ stay on your computer. The chichipes search engine (one binary) is
# downloaded from the project's GitHub release and checked against its SHA256SUMS.
# Built for linux/amd64 on purpose: it is also what Docker Desktop runs on Windows and (via emulation) on Apple-silicon Macs.
FROM --platform=linux/amd64 mambaorg/micromamba:1.5.10
USER root
RUN apt-get update && apt-get install -y --no-install-recommends git ca-certificates curl && rm -rf /var/lib/apt/lists/*
COPY environment.yml /tmp/environment.yml
RUN micromamba create -y -n primer_validation -f /tmp/environment.yml && micromamba clean -a -y
ARG CHICHIPES_VERSION=0.8.2
RUN set -e; d=https://github.com/CHOICHI-HWAN/TaqmanPrimerProbeValidator/releases/download/chichipes-v${CHICHIPES_VERSION}; a=chichipes-v${CHICHIPES_VERSION}-linux-amd64.tar.gz; \
    cd /tmp && curl -fsSL -O $d/$a && curl -fsSL -O $d/SHA256SUMS.txt && grep " $a\$" SHA256SUMS.txt | sha256sum -c - \
    && tar xzf $a && install -m 0755 $(find . -type f -name chichipes | head -n 1) /usr/local/bin/chichipes && rm -rf /tmp/chichipes-v* /tmp/SHA256SUMS.txt
ENV PATH=/opt/conda/envs/primer_validation/bin:$PATH \
    MFEPRIMER_BIN=/usr/local/bin/chichipes \
    PYTHONUNBUFFERED=1 \
    HOME=/tmp
WORKDIR /app
EXPOSE 8767
# the container listens on all its interfaces; docker-compose.yml publishes the port on 127.0.0.1 only (this computer)
CMD ["python3", "webapp/server.py", "--host", "0.0.0.0", "--port", "8767"]
