from flask import Flask , render_template, request,redirect,url_for,flash
from forms import RegistrationForm
app = Flask(__name__)
app.secret_key="my-secret-key"


@app.route("/",methods=["GET","POST"])
def register():
    form=RegistrationForm()
    if form.validate_on_submit():
        name=form.name.data
        email=form.email.data
        flash(f"Welcome, {name} ! you Registered Successfully", "success")
        return redirect(url_for("success"))
    return render_template("register.html",form=form)


@app.route("/success")
def success():
    return render_template("success.html")
        
    


















# @app.route("/feedback",methods= ["GET","POST"])
# def feedback():
#     if request.method=="POST":
#         name=request.form.get("username")
#         message=request.form.get("message")
        
#         return render_template("thankyou.html" ,user=name , message=message)
#     return render_template("feedback.html")


if __name__ == "__main__":
    app.run(debug=True)