##Simple app Routing 
from flask import Flask


# create a simple flask application 
app=Flask(__name__)

@app.route('/',methods=['GET'])
def welcome():
    return "Welcome to my small world"

## We can also use tags html tags in route functions 
"""@app.route('/',methods=['GET'])
def welcome():
    return "<h2>Welcome to my small world</h2>"""


@app.route('/index',methods=['GET'])
def index():
    return "<h2>Welcome to index page</h2> "


if __name__=="__main__":
    app.run(debug=True)   ### .run can rerun application when program is saved after changes 


