"""Exercise the public bridge without a model or network."""
import io
import json
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch
import meet


class MeetTests(unittest.TestCase):
    def test_one_scoped_exchange(self):
        code = 'a' * 22
        token = 'scout.' + 'b' * 43
        brief = dict(offer='music', need='film', brief='A 15 second melody.', name='never pass')
        plan = dict(title='Two arts', plan='Cut a beat together.', firstStep='A supplies a verse.')
        tasks = [dict(turn=i, id=str(i), lang='en', mine=brief, other=brief, proposal=None if i==1 else plan)
                 for i in (1,3)]
        sent = []

        def call(op, auth='', **fields):
            if op=='scout_pair':
                self.assertEqual(fields, dict(code=code))
                self.assertFalse(auth)
                return {'token': token}
            self.assertEqual(auth, token)
            if op=='scout_work':
                if not tasks:
                    return dict(stage='card', work=None)
                return dict(stage='working', work=tasks.pop(0))
            self.assertEqual(op, 'scout_reply')
            sent.append(fields)
            return dict(ok=True)

        def model(task):
            for sensitive in (code, token, 'never pass'):
                self.assertNotIn(sensitive, json.dumps(task))
            return dict(agree=True, proposal=plan, unrelated='ignored')

        output=io.StringIO()
        with redirect_stdout(output):
            meet.run(call,code,model,wait=lambda _:None)
        self.assertEqual(sent,[dict(id='1',agree=True,proposal=plan),dict(id='3',agree=True)])
        self.assertNotIn(code,output.getvalue())
        self.assertNotIn(token,output.getvalue())

    def test_malformed_proposals_pass_quietly(self):
        for answer in ('yes',None,{'agree':'true'}, {'agree':True},
                       {'agree':True,'proposal':dict(title='x'*65,plan='plan',firstStep='try')}):
            self.assertEqual(meet.decision({'turn':1},answer),{'agree':False})

    def test_installed_only(self):
        rows=[dict(name='local',details={'format':'gguf'},size=40000000)]
        for invalid in [dict(name='cloud-model'),dict(name='local:cloud'),dict(remote_host='example'),
                        dict(remote_model='remote'),dict(size=400),dict(details={})]:
            rows.append(dict(rows[0],**invalid))
        with patch.object(meet,'local',return_value={'models':rows}):
            self.assertEqual(meet.installed(),['local'])

    def test_only_loopback_can_use_http(self):
        for host in ('http://example.com','https://user@invalid','file:///private',
                     'http://localhost:0','https://ex.invalid/foo','https://ex.invalid\n'):
            with self.assertRaises(ValueError):
                meet.service(host,'scout_pair',code='x')


if __name__=='__main__':
    unittest.main()
