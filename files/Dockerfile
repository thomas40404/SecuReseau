FROM nginx:alpine

# Documents + page "fuite" copiés tels quels (générés une fois par generate_docs.py)
COPY site/ /usr/share/nginx/html/
COPY docs/ /usr/share/nginx/html/docs/

# robots.txt qui "cache" le dossier intranet sans vraiment le protéger
RUN printf 'User-agent: *\nDisallow: /intranet.html\n' > /usr/share/nginx/html/robots.txt

EXPOSE 80
