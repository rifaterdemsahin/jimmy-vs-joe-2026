FROM nginx:alpine
COPY nginx.conf /etc/nginx/conf.d/default.conf
COPY sanity.html review.html index.html scenes.json final-explainer-v4.mp4 /usr/share/nginx/html/
COPY scripts/vo.json /usr/share/nginx/html/scripts/
COPY qa/ /usr/share/nginx/html/qa/
COPY assets/me.jpg /usr/share/nginx/html/assets/
COPY assets/media/ /usr/share/nginx/html/assets/media/
EXPOSE 8080
CMD ["nginx", "-g", "daemon off;"]
