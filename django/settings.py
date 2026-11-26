SECRET_KEY="local-test-only-not-a-production-secret"
DEBUG=False
ALLOWED_HOSTS=["127.0.0.1","localhost"]
ROOT_URLCONF="urls"
INSTALLED_APPS=[]
MIDDLEWARE=[]
DATABASES={"default":{"ENGINE":"django.db.backends.sqlite3","NAME":":memory:"}}
