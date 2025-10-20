FROM nginx:1.27-alpine

WORKDIR /usr/share/nginx/html

COPY frontend /tmp/site

# Provide default env.js from example if not overridden at runtime
RUN mkdir -p /usr/share/nginx/html \
 && cp /tmp/site/index.html /usr/share/nginx/html/index.html \
 && cp /tmp/site/styles.css /usr/share/nginx/html/styles.css \
 && cp /tmp/site/app.js /usr/share/nginx/html/app.js \
 && if [ -f /tmp/site/env.js ]; then cp /tmp/site/env.js /usr/share/nginx/html/env.js; else cp /tmp/site/env.example.js /usr/share/nginx/html/env.js; fi

EXPOSE 80


