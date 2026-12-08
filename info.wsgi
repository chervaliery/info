import sys

sys.path.insert(0, "/var/www/info/")
from info import app

# Initialize WSGI app object
application = app
