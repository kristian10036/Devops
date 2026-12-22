FROM python:3.13-slim AS build
WORKDIR /build
COPY src/ src/
RUN python -m zipapp src -o app.pyz

FROM python:3.13-slim
WORKDIR /app
COPY --from=build /build/app.pyz .
ENV HELLO_BIND=0.0.0.0
EXPOSE 8080
USER 10001:10001
CMD ["python", "app.pyz"]
