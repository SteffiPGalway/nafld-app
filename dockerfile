FROM python:3.11-slim

# Create app directory
WORKDIR /nafldapp

# Install app dependencies
COPY requirements.txt ./

RUN pip install -r requirements.txt

# Bundle app source
COPY . .

RUN chmod a+x boot.sh

EXPOSE 6000
ENTRYPOINT ["./boot.sh"]