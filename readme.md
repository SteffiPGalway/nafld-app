# NAFLD Prediction APP

## Installation

1. Setup python virtual environment. Run `python3 -m venv venv`
2. Activate local environment. Run `. \venv\scripts\activate` on Windows or `. venv/bin/activate` on Mac/ Linux
3. Install dependencies. Run `pip install -r requirements.txt`

## Create Docker Image

To build a Docker image from a Dockerfile, use the command docker build. With -t or –tag we can set a name and optionally a tag in the name:tag format. With the docker image command you can obtain a list of images that you have locally.

`docker build -t nafld-app .`
`docker images`

## Run Docker container

With the image created you can now run the container version of the application with the docker run command. Without -d option the container would block your command prompt and runnung as foreground application. The -p option maps container ports to host ports. With the docker ps command you can see your running containers.

`docker run -it -p 5000:5000 -d nafld-app`
`docker ps`

## Testing Reset Password Functionality

To set up the email server, you will need to configure the followings settings in your virtual environment. For Windows, use set instead of export.

1. export MAIL_SERVER=`<smtp server>`
2. export export MAIL_PORT=587
3. export MAIL_USE_TLS=1
4. export MAIL_USERNAME=`<your-username>`
5. export MAIL_PASSWORD=`<your-password>`

If you wish to test the reset password functionality when app runs on docker container, you will need to configure it as follows:

`docker run --name nafld-app -it -p 5000:5000 -d nafld-app -e MAIL_SERVER=<smtp server> -e MAIL_PORT=587 -e MAIL_USE_TLS=true -e MAIL_USERNAME=<email address> -e MAIL_PASSWORD=<password> `

## Home Page

![Screenshot 1](/Images/home.png)

## Sign in Page

![Screenshot 2](/Images/login.png)

## Register Page

![Screenshot 3](/Images/register.png)

## Reset Password Page

![Screenshot 4](/Images/reset-password.png)

## NAFLD Form

![Screenshot 5](/Images/form.png)

## Result page

![Screenshot 6](/Images/result.png)

## History Page

![Screenshot 6](/Images/history.png)

## Details Page

![Screenshot 7](/Images/details.png)
