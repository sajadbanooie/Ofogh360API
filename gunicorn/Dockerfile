FROM python:latest
LABEL authors="Sajad Banooie"

ARG USERNAME
RUN useradd ${USERNAME} -m  -G www-data -s /bin/nologin
USER ${USERNAME}
COPY --chown=${USERNAME}:${USERNAME} ofogh360 /home/${USERNAME}/ofogh360
COPY --chown=${USERNAME}:${USERNAME} ofogh360api /home/${USERNAME}/ofogh360api
COPY --chown=${USERNAME}:${USERNAME} manage.py /home/${USERNAME}/
RUN mkdir "/home/ofogh360/static"
RUN mkdir "/home/ofogh360/data"
WORKDIR /home/${USERNAME}/
COPY --chown=${USERNAME}:${USERNAME} gunicorn/requirements.txt .
RUN pip install --upgrade pip
RUN pip install -r requirements.txt

WORKDIR /home/${USERNAME}/
USER $USERNAME
CMD python3 manage.py makemigrations ofogh360api
CMD python3 manage.py migrate
CMD python3 manage.py collectstatic
CMD gunicorn --bind 0.0.0.0:8000 ofogh360.wsgi:application