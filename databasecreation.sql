
-- Using the DROP TABLE logic as we do at work to not create a table if it already exists for easier testing
DROP TABLE IF EXISTS user;
DROP TABLE IF EXISTS migraine_episode;
DROP TABLE IF EXISTS comment;
DROP TABLE IF EXISTS triggers;
DROP TABLE IF EXISTS episode_trigger;

-- Using the same code set up as in PRO1002 WR4

-- user table --
CREATE TABLE user (id INTEGER NOT NULL PRIMARY KEY, name TEXT NOT NULL, email TEXT NOT NULL);

INSERT INTO user (name, email) VALUES ('Kristine', 'kristine@test.com')

-- migraine episode table --
CREATE TABLE migraine_episode (id INTEGER NOT NULL PRIMARY KEY, user_id INTEGER NOT NULL, date DATE NOT NULL,
    migraine_start TIME NOT NULL, migraine_end TIME NOT NULL, pain_level INTEGER NOT NULL, aura INTEGER NOT NULL,
    FOREIGN KEY (user_id) REFERENCES user(id));

-- episode trigger table -- 
CREATE TABLE episode_trigger (episode_id INTEGER NOT NULL, trigger_id INTEGER NOT NULL, FOREIGN KEY (episode_id)
        REFERENCES migraine_episode(id), FOREIGN KEY (trigger_id) REFERENCES trigger(id));

-- trigger table -- 
CREATE TABLE trigger (id INTEGER NOT NULL PRIMARY KEY,  trigger_name TEXT NOT NULL);

INSERT INTO trigger (trigger_name) VALUES ('Sensory Overload');
INSERT INTO trigger (trigger_name) VALUES ('Poor Sleep');
INSERT INTO trigger (trigger_name) VALUES ('Stress');
INSERT INTO trigger (trigger_name) VALUES ('Dehydration');
INSERT INTO trigger (trigger_name) VALUES ('Hormones');
INSERT INTO trigger (trigger_name) VALUES ('Low Blood Sugar');
INSERT INTO trigger (trigger_name) VALUES ('Weather Shifts');

-- comment table --
CREATE TABLE comment (id INTEGER NOT NULL PRIMARY KEY, episode_id INTEGER NOT NULL, title TEXT NOT NULL, comment_date DATE NOT NULL, comment_text TEXT NOT NULL,
    FOREIGN KEY (episode_id) REFERENCES migraine_episode(id));
