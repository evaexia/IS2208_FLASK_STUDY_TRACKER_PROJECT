from flask import Flask, render_template , abort, request, url_for, flash, redirect
import keygen
from TaskValidator import TaskValidator

app = Flask(__name__)
app.config['SECRET_KEY'] = keygen.generate_secret_key()
validator = TaskValidator()

# i'll make a dummy task object so then i can mess around with the task obj on the front end
# tasks = [ 
#             ["Gigi Murin", "Justice", "Huh? But it was funny! Don't get mad at me!"],
#             ["Shiori Novella", "Advent", "Don't you think that's a wonderful story?"],
#             ["Ouro Kronii", "Promise", "Kroniichiwa! It's me, perfection. Also synonymous for Ouro Kronii!"],
#             ["Mori Calliope", "Myth", "Dead Beats, listen up! Your Mori's been working hard for you!"],
#             ["Raora Panthera", "Justice", "Woah, this place looks delicious! Let's go check it out!"],
#             ["Koseki Bijou", "Advent", "I hope you'll feel my radiance!"]
# ]

tasks = []


@app.route('/')
def home_page():
    try:    
        return render_template('home_page.html', tasks=tasks)
    except:
        abort(404)


@app.route('/create_task', methods=("GET", "POST"))
def create_task_page():
    if request.method == "POST":
        title = request.form['title']
        subject = request.form['subject']
        description = request.form['desc']

        task = {}

        # validate values
        if validator.is_title_empty(title) == True:
            flash("Title cannot be empty!")
        elif validator.is_title_too_long(title) == True:
            flash("Title cannot exceed more than 50 characters.")
        else:
            # clean em up and save
            print("inside")
            task['title'] = title.strip()
            task['subject'] = subject.strip()
            task['desc'] = description.strip()
            tasks.append(task)
            return redirect(url_for('home_page'))
        
    try:
        return render_template('create_task.html')
    except:
        abort(404)


@app.route('/tasks/<int:taskID>')
def task_view_page(taskID):
    try:
        return render_template('task_view.html', task=tasks[taskID])
    except:
        abort(404)


@app.errorhandler(404)
def you_messed_up(error):
    return render_template('404.html', err=error), 404
