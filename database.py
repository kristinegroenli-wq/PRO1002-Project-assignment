#using the database.py in the ONF movies example as a guide for this build
import sqlite3
from pprint import pp

class MigraineDatabase:

 def __init__(self, database='migraine1.db'):
    self.database = database
    con = sqlite3.connect(database, autocommit=True)
    con.row_factory = sqlite3.Row
    self.connection = con

 def close(self):
        self.connection.close()

 def cursor(self):
       return self.connection.cursor()

 #found the strftime function on https://www.sqlitetutorial.net/sqlite-date-functions/sqlite-strftime-function/ to use for foratting the duration of the migraine episode in minutes. The strftime function is used to convert the start and end times of the migraine episode into seconds since 1970-01-01. Needed to divide by 60 to get duration in minutes.

 def episodes(self):
    cur = self.cursor()
    cur.execute("SELECT migraine_episode.*, (strftime('%s', migraine_end) - strftime('%s', migraine_start)) / 60 AS Duration, GROUP_CONCAT(triggers.trigger_name, ', ') AS trigger_names, CASE WHEN aura = 1 THEN 'Yes' ELSE 'No' END AS aura_yesno FROM migraine_episode LEFT JOIN episode_trigger ON migraine_episode.id = episode_trigger.episode_id LEFT JOIN triggers ON triggers.id = episode_trigger.trigger_id GROUP BY migraine_episode.id ORDER BY date DESC, migraine_start DESC")
    return cur.fetchall()

 def episode(self, episode_id):
    cur = self.cursor()
    cur.execute("SELECT migraine_episode.*, (strftime('%s', migraine_end) - strftime('%s', migraine_start)) / 60 AS Duration, GROUP_CONCAT(triggers.trigger_name, ', ') AS trigger_names, CASE WHEN aura = 1 THEN 'Yes' ELSE 'No' END AS aura_yesno FROM migraine_episode LEFT JOIN episode_trigger ON migraine_episode.id = episode_trigger.episode_id LEFT JOIN triggers ON triggers.id = episode_trigger.trigger_id WHERE migraine_episode.id = ?", (episode_id,))
    return cur.fetchone()

 def triggers(self):
    cur = self.cursor()
    cur.execute('SELECT * FROM triggers')
    return cur.fetchall()

 def trigger(self, trigger_id):
    cur = self.cursor()
    cur.execute('SELECT * FROM triggers WHERE id = ?', (trigger_id,))
    return cur.fetchone()

#all triggers on a migrain episode

 def episode_trigger(self, episode_id):
    cur = self.cursor()
    cur.execute('SELECT * FROM triggers JOIN episode_trigger ON triggers.id = episode_trigger.trigger_id WHERE episode_trigger.episode_id = ?', (episode_id,))
    return cur.fetchall()


#triggers and the episodes with that trigger

 def trigger_episodes(self, trigger_id):
    cur = self.cursor()
    cur.execute('SELECT migraine_episode.* FROM migraine_episode JOIN episode_trigger ON migraine_episode.id = episode_trigger.episode_id WHERE episode_trigger.trigger_id = ?', (trigger_id,))
    return cur.fetchall()

 def comments(self, episode_id):
    cur = self.cursor()
    cur.execute('SELECT * FROM comment WHERE episode_id = ?',(episode_id,))
    return cur.fetchall()


#adding episode

 def add_episode(self, episode):
    cur = self.cursor()
    cur.execute('INSERT INTO migraine_episode (user_id, date, migraine_start, migraine_end, pain_level, aura) '
            'VALUES (?, ?, ?, ?, ?, ?)', (1, episode['date'], episode['migraine_start'], episode['migraine_end'], episode['pain_level'],episode['aura']))
    id = cur.lastrowid
    return id

#editing an episode
 def edit_episode(self, episode):
    cur = self.cursor()
    cur.execute('UPDATE migraine_episode SET date = ?, migraine_start = ?, migraine_end = ?, pain_level = ?, aura = ? WHERE id = ?',
            (episode['date'], episode['migraine_start'], episode['migraine_end'], episode['pain_level'],episode['aura'], episode['id'] ))
    

#connecting trigger to episode

 def set_triggers(self, episode_id, triggers):
    cur = self.cursor()
    cur.execute('DELETE FROM episode_trigger WHERE episode_id = ?', (episode_id,))
    cur.executemany('INSERT INTO episode_trigger (episode_id, trigger_id) VALUES (?,?)', triggers)


#adding comment to episode
 def add_comment(self, comment):
    cur = self.cursor()
    cur.execute('INSERT INTO comment (episode_id, title, comment_date, comment_text) VALUES (?, ?, ?, ?)', (comment['episode_id'], comment['title'], comment['comment_date'], comment['comment_text']))

    