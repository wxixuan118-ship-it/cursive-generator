# Anysites builds this image on every push to main (same setup as fishcareai.com):
# nginx serves public/ and nginx.conf carries the 301s, the 404 page and cache headers.
# Docker Hub is unreachable from the anysites build worker; ECR Public mirrors the
# same Docker Official Image.
FROM public.ecr.aws/docker/library/nginx:alpine
COPY public/ /usr/share/nginx/html/
COPY nginx.conf /etc/nginx/conf.d/default.conf
# public/ may hold meta-refresh fallback stubs for hosts that serve it statically.
# nginx answers those URLs with real 301s, so drop the stubs from the image: left in,
# they make <dir>/index.html look like a live page and add a redirect hop.
RUN find /usr/share/nginx/html -name '*.html' -exec grep -l 'http-equiv="refresh"' {} + | xargs -r rm -f \
 && find /usr/share/nginx/html -type d -empty -delete
EXPOSE 3000
CMD ["nginx", "-g", "daemon off;"]
