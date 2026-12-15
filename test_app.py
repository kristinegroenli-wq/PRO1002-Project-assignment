import shared_setup
from bs4 import BeautifulSoup

import app as main_app

class AppTestCase(shared_setup.MigraineTestCase):
    def setUp(self):
        super().setUp()

        app = main_app.app
        main_app.database = self.database
        main_app.config['DEBUG'] = True
        self.app = app.test_client()
        self.app.testing = True

    def test_main(self):
        response = self.app.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn('2026-12-05', response.text)

    def test_navigate_to_episode(self):
        response = self.app.get('/')
        self.assertEqual(response.status_code, 200)
        
        soup = BeautifulSoup(response.data, 'html.parser')
        link = soup.find('a', href='/episode/7')
        next_response = self.app.get(link)

        self.assertEqual(next_response.status_code, 200)
        self.assertIn('2026-12-05', next_response.text)
        self.assertIn('Stress', next_response.text)

    def test_new_episode(self):
        response = self.app.get('/episode/new')
        self.assertEqual(response.status_code, 200)

        soup = BeautifulSoup(response.data, 'html.parser')
        url = soup.find('form')['action']
        save_response = self.app.post(url, data={
            'id': '',
            'date': '2026-12-10',
            'migraine_start': '08:00',
            'migraine_end': '10:00',
            'pain_level': '5',
            'aura': '1',
            'trigger_ids': [1],
            }, follow_redirects=True)
        self.assertEqual(len(save_response.history), 1)
        self.assertEqual(save_response.request.path, '/episode/11')
        self.assertEqual(save_response.status_code, 200) 


    def test_edit_episode(self):
        response = self.app.get('/episode/7/edit')
        self.assertEqual(response.status_code, 200)

        soup = BeautifulSoup(response.data, 'html.parser')
        url = soup.find('form')['action']
        save_response = self.app.post(url, data={
            'id': '7',
            'date': '2026-12-01',
            'migraine_start': '12:00',
            'migraine_end': '14:15',
            'pain_level': 5,
            'aura': 1,
            'trigger_ids': [7],
            }, follow_redirects=True)
        self.assertEqual(len(save_response.history), 1)
        self.assertEqual(save_response.request.path, '/episode/7')
        self.assertEqual(save_response.status_code, 200)


    def test_triggers(self):
        response = self.app.get('/triggers')
        self.assertEqual(response.status_code, 200)
        self.assertIn('Sensory Overload', response.text)

    def test_save_comment(self):
        response = self.app.post('/comment/save', data={
            'episode_id': 7,
            'title': 'Test Comment',
            'comment_date': '2026-12-05',
            'comment_text': 'This is a test comment.'
        }, follow_redirects=True)
        self.assertEqual(len(response.history), 1)
        self.assertEqual(response.request.path, '/episode/7')
        self.assertEqual(response.status_code, 200)
        self.assertIn('This is a test comment.', response.text)