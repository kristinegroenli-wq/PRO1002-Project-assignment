
-- Using the DROP TABLE logic as we do at work to remove existing tables for easier testing
DROP TABLE IF EXISTS triggers;
DROP TABLE IF EXISTS episode_trigger;
DROP TABLE IF EXISTS comment;
DROP TABLE IF EXISTS migraine_episode;
DROP TABLE IF EXISTS user;


 --Using the same code set up as in PRO1002 WR4

-- user table --
CREATE TABLE user (id INTEGER NOT NULL PRIMARY KEY, name TEXT NOT NULL, email TEXT NOT NULL);

INSERT INTO user (name, email) VALUES ('Kristine', 'kristine@test.com');

-- migraine episode table --
CREATE TABLE migraine_episode (id INTEGER NOT NULL PRIMARY KEY, user_id INTEGER NOT NULL, date DATE NOT NULL,
    migraine_start TIME NOT NULL, migraine_end TIME NOT NULL, pain_level INTEGER NOT NULL, aura INTEGER NOT NULL,
    FOREIGN KEY (user_id) REFERENCES user(id));

INSERT INTO migraine_episode (user_id, date, migraine_start, migraine_end, pain_level, aura) VALUES (1, '2026-10-01', '08:00', '09:00', 3, 1);
INSERT INTO migraine_episode (user_id, date, migraine_start, migraine_end, pain_level, aura) VALUES (1, '2026-10-05', '20:00', '21:30', 1, 0);
INSERT INTO migraine_episode (user_id, date, migraine_start, migraine_end, pain_level, aura) VALUES (1, '2026-10-10', '14:00', '16:00', 5, 1);
INSERT INTO migraine_episode (user_id, date, migraine_start, migraine_end, pain_level, aura) VALUES (1, '2026-11-02', '10:00', '11:00', 7, 1);
INSERT INTO migraine_episode (user_id, date, migraine_start, migraine_end, pain_level, aura) VALUES (1, '2026-11-05', '08:00', '09:00', 3, 0);
INSERT INTO migraine_episode (user_id, date, migraine_start, migraine_end, pain_level, aura) VALUES (1, '2026-11-15', '08:30', '10:00', 2, 1);
INSERT INTO migraine_episode (user_id, date, migraine_start, migraine_end, pain_level, aura) VALUES (1, '2026-12-01', '12:00', '14:15', 8, 1);
INSERT INTO migraine_episode (user_id, date, migraine_start, migraine_end, pain_level, aura) VALUES (1, '2026-12-03', '07:00', '09:00', 2, 0);
INSERT INTO migraine_episode (user_id, date, migraine_start, migraine_end, pain_level, aura) VALUES (1, '2026-12-05', '06:30', '09:00', 1, 1);
INSERT INTO migraine_episode (user_id, date, migraine_start, migraine_end, pain_level, aura) VALUES (1, '2026-12-05', '14:30', '18:00', 3, 0);

-- episode trigger table -- 
CREATE TABLE episode_trigger (episode_id INTEGER NOT NULL, trigger_id INTEGER NOT NULL, FOREIGN KEY (episode_id)
       REFERENCES migraine_episode(id), FOREIGN KEY (trigger_id) REFERENCES triggers(id));

INSERT INTO episode_trigger (episode_id, trigger_id) VALUES(1, 1);
INSERT INTO episode_trigger (episode_id, trigger_id) VALUES(1, 2);
INSERT INTO episode_trigger (episode_id, trigger_id) VALUES(2, 2);
INSERT INTO episode_trigger (episode_id, trigger_id) VALUES(3, 3);
INSERT INTO episode_trigger (episode_id, trigger_id) VALUES(3, 4);
INSERT INTO episode_trigger (episode_id, trigger_id) VALUES(4, 4);
INSERT INTO episode_trigger (episode_id, trigger_id) VALUES(5, 5);
INSERT INTO episode_trigger (episode_id, trigger_id) VALUES(6, 6);
INSERT INTO episode_trigger (episode_id, trigger_id) VALUES(7, 7);
INSERT INTO episode_trigger (episode_id, trigger_id) VALUES(8, 1);
INSERT INTO episode_trigger (episode_id, trigger_id) VALUES(9, 2);
INSERT INTO episode_trigger (episode_id, trigger_id) VALUES(10, 3);

-- trigger table -- 
CREATE TABLE triggers (id INTEGER NOT NULL PRIMARY KEY,  trigger_name TEXT NOT NULL);

INSERT INTO triggers (trigger_name) VALUES ('Sensory Overload');
INSERT INTO triggers (trigger_name) VALUES ('Poor Sleep');
INSERT INTO triggers (trigger_name) VALUES ('Stress');
INSERT INTO triggers (trigger_name) VALUES ('Dehydration');
INSERT INTO triggers (trigger_name) VALUES ('Hormones');
INSERT INTO triggers (trigger_name) VALUES ('Low Blood Sugar');
INSERT INTO triggers (trigger_name) VALUES ('Weather Shifts');

 --comment table --
CREATE TABLE comment (id INTEGER NOT NULL PRIMARY KEY, episode_id INTEGER NOT NULL, title TEXT NOT NULL, comment_date DATE NOT NULL, comment_text TEXT NOT NULL,
    FOREIGN KEY (episode_id) REFERENCES migraine_episode(id));

INSERT INTO comment (episode_id, title, comment_date, comment_text) VALUES (1, 'light headache', '2026-10-01', 'medication worked after one hour');
INSERT INTO comment (episode_id, title, comment_date, comment_text) VALUES (2, 'only 2 hours of sleep', '2026-10-05', 'poor sleep tonight');
INSERT INTO comment (episode_id, title, comment_date, comment_text) VALUES (3, 'bad migraine today', '2026-10-10', 'had to leave work because of migraine');
INSERT INTO comment (episode_id, title, comment_date, comment_text) VALUES (4, 'medication not working', '2026-11-02', 'had to take doble dose of immigran');
INSERT INTO comment (episode_id, title, comment_date, comment_text) VALUES (5, 'no aura', '2026-11-05', 'no aura, but had to avoid bright lights');
INSERT INTO comment (episode_id, title, comment_date, comment_text) VALUES (6, 'forgot to eat lunch', '2026-11-15', 'the migraine was probably caused by too little food');
INSERT INTO comment (episode_id, title, comment_date, comment_text) VALUES (7, 'big temperature changes', '2026-12-01', 'felt pressure in my head before the migraine episode');
INSERT INTO comment (episode_id, title, comment_date, comment_text) VALUES (8, 'too much noise at work', '2026-12-03', 'felt that there was too much noise at work today');
INSERT INTO comment (episode_id, title, comment_date, comment_text) VALUES (9, 'woke up a lot during the night', '2026-12-05', 'woke up about 5 times, had trouble getting back to sleep. Had a migraine when I woke up');
INSERT INTO comment (episode_id, title, comment_date, comment_text) VALUES (10, 'stressful day', '2026-12-03', 'didnt have time to take a break at work, too many meeting. Felt a migraine episode coming after work');

--SELECT * FROM user