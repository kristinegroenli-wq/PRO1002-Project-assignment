import shared_setup

from database import MigraineDatabase

class DatabaseTestCase(shared_setup.MigraineTestCase):
    def test_episodes(self):
        episodes = self.database.episodes()
        self.assertEqual(len(episodes), 10) 
        expected = {'id': 10, 
                    'user_id': 1, 
                    'date': '2026-12-05', 
                    'migraine_start': '14:30', 
                    'migraine_end': '18:00', 
                    'pain_level': 3, 
                    'aura': 0, 
                    'Duration': 210, 
                    'trigger_names': 'Stress', 
                    'aura_yesno': 'No'}
        self.assertEqual(dict(episodes[0]), expected)


    def test_episode(self):
        episode = self.database.episode(7)
        expected = {'id': 7, 
                    'user_id': 1, 
                    'date': '2026-12-01', 
                    'migraine_start': '12:00', 
                    'migraine_end': '14:15', 
                    'pain_level': 8, 
                    'aura': 1, 
                    'Duration': 135, 
                    'trigger_names': 'Weather Shifts', 
                    'aura_yesno': 'Yes'}
        self.assertEqual(dict(episode), expected)

    def test_trigger(self):
        trigger = self.database.trigger(1)
        expected = {'id': 1, 'trigger_name': 'Sensory Overload'}
        self.assertEqual(dict(trigger), expected)

    def test_triggers(self):
        triggers = self.database.triggers()
        self.assertEqual(len(triggers), 7)
        expected = {'id': 1, 'trigger_name': 'Sensory Overload'}
        self.assertEqual(dict(triggers[0]), expected)    

    def test_episode_trigger(self):
        triggers = self.database.episode_trigger(7)
        self.assertEqual(len(triggers), 1)
        expected = {'id': 7, 'trigger_name': 'Weather Shifts', 'episode_id': 7, 'trigger_id': 7}
        self.assertEqual(dict(triggers[0]), expected)


    def test_add_episode(self):
        episode = {'date': '2026-10-01', 'migraine_start': '08:00', 'migraine_end': '09:00', 'pain_level': 3, 'aura': 1}
        id = self.database.add_episode(episode)
        self.assertEqual(id, 11)

    def test_edit_episode(self):
        episode1 = dict(self.database.episode(7))
        episode1['pain_level'] = 5
        self.database.edit_episode(episode1)
        episode2 = dict(self.database.episode(7))
        self.assertEqual(episode2, episode1)

    def test_trigger_episodes(self):
        episodes = self.database.trigger_episodes(1)
        expected = 2
        self.assertEqual(len(episodes), expected)

    def test_comments(self):
        comments = self.database.comments(7)
        expected = 1
        self.assertEqual(len(comments), expected)

    def test_add_comment(self):
        comment = {'episode_id': 7, 'title': 'test', 'comment_date': '2026-12-01', 'comment_text': 'test comment.'}
        self.database.add_comment(comment)
        comments = self.database.comments(7)
        self.assertEqual(len(comments), 2)