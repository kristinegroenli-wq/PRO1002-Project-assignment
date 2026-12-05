#using the database.py in the ONF movies example as a guide for this build
import sqlite3
from pprint import pp

con = sqlite3.connect("migraine.db")
con.row_factory = sqlite3.Row
cur = con.cursor()

def episodes():
    cur.execute('SELECT * FROM migraine_episode ORDER BY date DESC')
    return cur.fetchall()

def episode(episode_id):
    cur.execute('SELECT * FROM migraine_episode WHERE id = ?', (episode_id,))
    return cur.fetchone()

def triggers():
    cur.execute('SELECT * FROM triggers')
    return cur.fetchall()

def trigger(trigger_id):
    cur.execute('SELECT * FROM triggers WHERE id = ?', (trigger_id,))
    return cur.fetchone()

#all triggers on a migrain episode

def episode_triggers(episode_id):
    cur.execute('SELECT * FROM triggers JOIN episode_trigger ON triggers.id = episode_trigger.trigger_id WHERE episode_trigger.episode_id = ?', (episode_id,))
    return cur.fetchall()


#triggers and the episodes with that trigger

def triggers_episodes(trigger_id)