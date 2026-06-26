from flask import Flask,redirect,request,render_template
from flask_sqlalchemy import SQLAlchemy
import os



app=Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"]="sqlite:///moviesdb.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"]=False

db=SQLAlchemy(app)

class MyMovie(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    tit=db.Column(db.String(100),nullable=False)
    image = db.Column(db.String(200))
    genr=db.Column(db.String(100), nullable=False)
    rate=db.Column(db.Integer, default=0)
    desc=db.Column(db.String(100), nullable=False)
    def __repr__(self):
        return f"Movie {self.id}"


@app.route("/", methods=["GET", "POST"])
def home():
    if request.method=="POST":
        ftit=request.form["tt"]
        fimg=request.files["image"]
        fgenr=request.form["gen"]
        frate=request.form["r"]
        fdesc=request.form["desc"]
        fimg.save(os.path.join("static", fimg.filename))
        dbmovie=MyMovie(tit=ftit, genr=fgenr, rate=frate, desc=fdesc, image=fimg.filename)
        try:
            db.session.add(dbmovie)
            db.session.commit()
            return redirect("/")
        except Exception as e:
            return f"ERROR {e}"
    else:
        allmovies=MyMovie.query.all()
        return render_template("index.html", allmovies=allmovies)

@app.route("/addmovie") 
def addmovie():
    return render_template("addmovie.html")   


@app.route("/delete/<int:id>") 
def delete(id):
    deletem=MyMovie.query.get_or_404(id)
    try:
        db.session.delete(deletem)
        db.session.commit()
        return redirect("/")
    except:
        return "There was a problem deleting the movie"
    

@app.route("/edit/<int:id>", methods=["POST","GET"])
def edit(id):
    editm=MyMovie.query.get_or_404(id)
    if request.method=="POST":
        editm.tit=request.form["tt"]
        fimg=request.files["image"]
        fimg.save(os.path.join("static", fimg.filename))
        editm.image = fimg.filename
        editm.genr=request.form["gen"]
        editm.rate=request.form["r"]
        editm.desc=request.form["desc"]
        db.session.commit()
        return redirect("/")
    return render_template("editmovie.html", editm=editm) 




if __name__=="__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)