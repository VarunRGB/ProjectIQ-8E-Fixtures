from flask import Flask as F
web=F(__name__)
@web.get("/")
def home():
    return "PIQ inferred smoke"
