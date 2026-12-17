FROM nginx:alpine
COPY website/public/ /usr/share/nginx/html/
COPY assets/steward.png /usr/share/nginx/html/steward.png
EXPOSE 80
