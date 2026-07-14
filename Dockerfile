# Phase 0 root Dockerfile placeholder.
# Application-specific production Dockerfiles live under docker/.
FROM alpine:3.21

WORKDIR /workspace
COPY README.md ./README.md

CMD ["cat", "README.md"]

