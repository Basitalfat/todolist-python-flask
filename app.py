from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///todo.db'
db = SQLAlchemy(app)

# Model tugas
class Todo(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    task = db.Column(db.String(100), nullable=False)

# Route utama
@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        task_content = request.form['task']
        if task_content.strip():
            new_task = Todo(task=task_content)
            db.session.add(new_task)
            db.session.commit()
        return redirect("/")
    
    tasks = Todo.query.all()
    return render_template("index.html", tasks=tasks)

    # Route untuk hapus
@app.route("/delete/<int:id>")
def delete(id):
    task_to_delete = Todo.query.get_or_404(id)
    db.session.delete(task_to_delete)
    db.session.commit()
    return redirect("/")

@app.route("/about")
def about():
    return render_template("about.html")

if __name__ == "__main__":
  with app.app_context():
        db.create_all()
  app.run(debug=True)