# from flask import Flask,render_template,request
# app =Flask(__name__)

# @app.route('/')
# def Hello():
#     return render_template('home.html')

# @app.route('/<name>')
# def welcome(name):
#     return f'welcome {name} to my website'

# @app.route('/users',methods=['GET','POST'])
# def users():
#     users={'dina':'dina@gmail.com',
#            'Ahmed':'ahmed@gmail.com'}
#     if request.method=='GET':
#         return f'users are {users}'
#     elif request.method=='POST':
#         return 'the request is post'
# x=23
# @app.route('/hello')
# def hello():
#     name='Dina Rashid'
#     s='dina@example'
#     return render_template('hello.html',n=name,g=s)

# from flask_wtf import FlaskForm
# from wtforms import StringField,SubmitField,PasswordField,EmailField
# from wtforms.validators import DataRequired,Length,Email
# app.config['SECRET_KEY']='mysecretkey'
# class RegistrationForm(FlaskForm):
#     username=StringField('Username',validators=[DataRequired(),Length(min=2,max=20)])
#     email=EmailField('Email',validators=[DataRequired()])
#     password=PasswordField('Password',validators=[DataRequired()])
#     submit=SubmitField('Sign Up')

# @app.route('/register',methods=['GET','POST'])
# def reg():
#     form=RegistrationForm()
#     return render_template('register.html',form=form)

from flask import Flask, render_template,request,redirect,url_for,jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
app=Flask(__name__)
app.config['SECRET_KEY']='mysecretkey'
app.config['SQLALCHEMY_DATABASE_URI']='sqlite:///data.db'
db=SQLAlchemy(app)
migrate=Migrate(app,db)
class Job(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    title=db.Column(db.String(50),nullable=False)
    company=db.Column(db.String(50),nullable=False)
    location=db.Column(db.String(50),nullable=False)

@app.route('/')
def home():
    return render_template('base.html')

@app.route('/jobs')
def jobs():
    jobs=Job.query.all()
    return render_template('jobs.html',jobs=jobs)

@app.route('/create',methods=['GET','POST'])
def create():
    if request.method=='POST':
        title=request.form['title']
        company=request.form['company']
        location=request.form['location']
        job=Job(title=title,company=company,location=location)
        db.session.add(job)
        db.session.commit()
        return redirect(url_for('jobs'))
    return render_template('create_job.html')

@app.route('/api/jobs',methods=['GET'])
def get_jobs():
    jobs=Job.query.all()
    data=[]
    for job in jobs:
        _job={}
        _job['id']=job.id
        _job['title']=job.title
        _job['company']=job.company
        _job['location']=job.location
        data.append(_job)
    #return {'jobs':data}
    return jsonify(data)

@app.route('/api/jobs/<id>',methods=['GET'])
def get_job(id):
    job=Job.query.get_or_404(id)
    data={'id':job.id,'title':job.title,'company':job.company,'location':job.location}
    return jsonify(data)

@app.route('/api/jobs/update/<id>',methods=['PUT'])
def update_job(id):
    job=Job.query.get_or_404(id)
    if request.method=='PUT':
        data=request.get_json()
        job.title=data['title']
        job.company=data['company']
        job.location=data['location']
        db.session.commit()
        return 'job updated successfully'
    
@app.route('/api/jobs/delete/<id>',methods=['DELETE'])
def delete_job(id):
    job=Job.query.get_or_404(id)
    db.session.delete(job)
    db.session.commit()
    return 'job deleted successfully'