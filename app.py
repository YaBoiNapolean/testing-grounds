from dotenv import load_dotenv
import os

load_dotenv ()

print ("--------------------")

EMAIL_ADDR = os.getenv ("EMAIL_ADDR")
PASSWORD = os.gentev ("PASSWORD")


login_info = {
    'email': EMAIL_ADDR,
    'password': PASSWORD
}

print ("--------------------")

print ("Login info is", login_info)