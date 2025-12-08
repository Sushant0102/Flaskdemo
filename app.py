##Simple app Routing 
from flask import Flask,render_template,request,redirect,url_for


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


# variable rule 

@app.route('/success/<int:score>')      ## Given the variable rule int to variable score
def success(score):
    return "The person has passed and the score:" + str(score)  ## here you can typecast also 

@app.route('/failure/<int:score>')      ## Given the variable rule int to variable score
def failure(score):
    return "The person has failed and the score:" + str(score)  ## here you can typecast also 


@app.route('/form',methods=['GET','POST'])
def form():
    if request.method=="GET":
        return render_template('form.html')
    else:
        maths=float(request.form['maths'])
        science=float(request.form['science'])
        history=float(request.form['history'])
        average_marks=(maths+science+history)/3

        res=""
        if average_marks>=50:
            res="success"
        else:
            res="failure"
        
        return redirect(url_for(res,score=average_marks))

      ##  return render_template('form.html',score=average_marks)

    


if __name__=="__main__":
    app.run(host="0.0.0.0", debug=True)   ### .run can rerun application when program is saved after changes 


 