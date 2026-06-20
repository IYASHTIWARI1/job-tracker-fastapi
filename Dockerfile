FROM python:3.12-slim

WORKDIR /app

COPY . .

RUN chmod +x start.sh

COPY . .

EXPOSE 8000

CMD ["./start.sh"]