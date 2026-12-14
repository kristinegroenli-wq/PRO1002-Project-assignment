#using the same code set up from the ONF movies example
from flask import Flask, g, render_template, request, redirect, url_for
from database import MigraineDatabase
app= Flask('Migraine Diary', static_folder='static')
database = None

@app.before_request
def load_db():
    if database:
        g.db = database
    else:
        g.db = MigraineDatabase()

#page 1, all migraine episodes
@app.route("/")
def index():
    response = render_template('main.html', episodes=g.db.episodes())
    return response

#page 2, one migraine episode
@app.route('/episode/<int:id>')
def show_episode(id):
    response = render_template('oneepisode.html', episode=g.db.episode(id), comments=g.db.comments(id))
    return response

@app.route('/episode/<int:id>/edit')
def edit_episode(id):
    selected_triggers = g.db.episode_trigger(id)
    selected_ids = [trigger['id'] for trigger in selected_triggers]
    response = render_template('episode-form.html',
        episode=g.db.episode(id),
        triggers=g.db.triggers(),
        selected_ids=selected_ids)
        
    return response


#save comment
@app.route('/comment/save', methods=['POST'])
def save_comment():
    comment = request.form
    if comment.get('comment_text', '') == '':
        return "Comment cannot be empty.", 400
    g.db.add_comment(comment)
    return redirect(
        url_for('show_episode', id=comment['episode_id']))

#page 3, new migraine episode
@app.route('/episode/new')
def new_episode():
    response = render_template('episode-form.html', episode={}, triggers=g.db.triggers(), selected_ids=[])
    return response
@app.route('/episode/save', methods=['POST'])
def save_episode():
    episode = request.form
    pain_level = request.form.get('pain_level', type=int) 
    if pain_level is None or pain_level < 0 or pain_level > 10:
        return "Pain level must be between 0 and 10.", 400
        
    id = episode['id']
    if id == '':
        id = g.db.add_episode(episode)
    else:
        g.db.edit_episode(episode)
    _set_triggers(g, int(id), episode)
    return redirect(
        url_for('show_episode', id=id))


#connecting trigger to episode
def _set_triggers(g, episode_id, form):
    trigger_ids = form.getlist('trigger_ids')
    episode_ids = [episode_id] *len(trigger_ids)
    episode_triggers = list(zip(episode_ids, trigger_ids))
    g.db.set_triggers(episode_id, episode_triggers)


    #page 4, triggers (showing all triggers and episodes connected to one trigger)
@app.route('/triggers')
def show_triggers():
    triggers = g.db.triggers()
    episodes = {} #creating a dictionary to store episodes for each trigger (using the ONF example from collections 2 - dictionaries in module 2)
    for trigger in triggers:
        episodes[trigger['id']] = g.db.trigger_episodes(trigger['id'])
    response = render_template('triggers.html', triggers=triggers, episodes=episodes)
    return response



if __name__ == "__main__":
    app.run(debug=True)


