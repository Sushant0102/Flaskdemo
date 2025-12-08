# base image 

FROM python=3.10

#workdir

WORKDIR /app

# copy 

COPY ./app

# run

RUN pip install -r requirements.txt

# port 

EXPORT 5000

# command 

CMD ["python","./app.py"]