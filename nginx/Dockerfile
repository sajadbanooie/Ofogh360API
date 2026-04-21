FROM nginx:latest
LABEL authors="Sajad Banooie"

COPY nginx/ofogh360.conf /etc/nginx/conf.d/
RUN rm /etc/nginx/conf.d/default.conf
EXPOSE 80

CMD nginx -g 'daemon off;'
