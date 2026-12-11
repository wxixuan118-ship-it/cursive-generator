# Anysites builds this image on every push to main (same setup as fishcareai.com):
# nginx serves public/ and nginx.conf carries the 301s, the 404 page and cache headers.
# Docker Hub is unreachable from the anysites build worker; ECR Public mirrors the
# same Docker Official Image.
FROM public.ecr.aws/docker/library/nginx:alpine
COPY public/ /usr/share/nginx/html/
COPY nginx.conf /etc/nginx/conf.d/default.conf
EXPOSE 3000
CMD ["nginx", "-g", "daemon off;"]
