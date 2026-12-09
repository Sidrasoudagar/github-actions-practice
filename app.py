# this code  is from https://www.google.com/search?q=how+to+use+the+linter+in+python+file%2F&oq=how+to+use+the+linter+in+python+file%2F&gs_lcrp=EgZjaHJvbWUyBggAEEUYOTIHCAEQIRigATIHCAIQIRigATIHCAMQIRifBdIBCjEyMjc1ajBqMTWoAgiwAgHxBVaI5wPUbYx2&sourceid=chrome&source=chrome.rb&ie=UTF-8
from flask import flask, render_template
app =  Flask(__name__)

@app.route('/')
def hello_world():
    return render_template('index.html')

@app.route('/health')
def health():
    return 'Server is up and running'
